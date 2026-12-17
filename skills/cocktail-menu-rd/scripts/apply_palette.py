#!/usr/bin/env python3
"""Áp bảng màu lên file .xlsx: python apply_palette.py in.xlsx out.xlsx
Bảng màu M (lime và cam). Header = ô có nền tối hoặc lime sẵn; tên món = ô bắt đầu bằng "1. ". Cột ghi chú = header chứa 'Notes' hoặc 'Storage'."""
import re
import sys
from copy import copy
import openpyxl
from openpyxl.styles import Border, PatternFill, Side

INK, LIME, ORANGE, BODY, NOTE = "FF1A1C16", "FFC6F432", "FFFF6B3D", "FFFAF6EA", "FFFFE6DC"

def solid(c):
    return PatternFill("solid", fgColor=c)

def is_dark(cell):
    if cell.fill.fill_type != "solid":
        return False
    v = cell.fill.fgColor.rgb
    if not isinstance(v, str):
        return False
    if v == LIME:
        return True
    r, g, b = (int(v[i:i + 2], 16) for i in (2, 4, 6))
    return 0.299 * r + 0.587 * g + 0.114 * b < 120

def main(src, dst):
    wb = openpyxl.load_workbook(src)
    for ws in wb:
        merged = {(r, c): m for m in ws.merged_cells.ranges
                  for r in range(m.min_row, m.max_row + 1)
                  for c in range(m.min_col, m.max_col + 1)}
        dark = {(c.row, c.column) for row in ws.iter_rows() for c in row if is_dark(c)}
        dark |= {k for k, m in merged.items() if (m.min_row, m.min_col) in dark}
        notes = set()
        for row in ws.iter_rows():
            heads = [c for c in row if (c.row, c.column) in dark]
            if len(heads) > 1:
                notes = {c.column for c in heads
                         if isinstance(c.value, str) and ("Notes" in c.value or "Storage" in c.value)}
            for cell in row:
                key = (cell.row, cell.column)
                m = merged.get(key)
                styled = (cell.value is not None or cell.fill.fill_type == "solid" or m
                          or (cell.border.bottom and cell.border.bottom.style))
                if not styled:
                    continue
                font = copy(cell.font)
                is_name = isinstance(cell.value, str) and re.match(r"\d+\. ", cell.value)
                if is_name:
                    cell.fill = solid(ORANGE)
                elif key in dark:
                    cell.fill = solid(LIME)
                    b = copy(cell.border)
                    cell.border = Border(left=b.left, right=b.right, top=b.top,
                                         bottom=Side("thick", color=ORANGE))
                else:
                    note = cell.column in notes and not (m and m.max_col > m.min_col)
                    cell.fill = solid(NOTE if note else BODY)
                font.color = INK
                cell.font = font
    wb.save(dst)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
