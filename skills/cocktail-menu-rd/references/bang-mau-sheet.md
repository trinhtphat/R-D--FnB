# Cập nhật bảng màu file Sheet: M - Lime và cam

- **Ngày:** 17/12/2026
- **Người duyệt:** Phát
- **Phạm vi:** file sheet trong project R&D Cocktail Menu
- **Trạng thái:** đã duyệt, thay cho bảng màu D (Đường chạy: đen và neon)

## Mục tiêu
Các file sheet có một nhận diện thống nhất theo phong cách sporty: tươi, năng động, dễ scan.

## Color tokens

| Token | Mã màu | Vị trí dùng |
|---|---|---|
| `header-bg` | `#C6F432` | Nền header |
| `header-border` | `#FF6B3D` | Vạch 3px dưới header |
| `name-bg` | `#FF6B3D` | Cột tên món |
| `body-bg` | `#FAF6EA` | Nền thân bảng |
| `note-bg` | `#FFE6DC` | Cột ghi chú |
| `text` | `#1A1C16` | Toàn bộ chữ |

## Quy tắc dùng
1. Chữ luôn là `#1A1C16`.
2. Không dùng `#C6F432` làm màu chữ trên nền kem hoặc trắng vì gần như không đọc được.
3. Bảng dài trên 15-20 dòng, nếu cột cam bị gắt: đổi `name-bg` sang `#FFE6DC`, giữ `#FF6B3D` làm vạch nhấn.
4. Đổi màu không đổi bố cục: giữ layout 4 cột theo mẫu Sora.

## Checklist trước khi xuất file
- [ ] Header đúng nền lime, có vạch cam
- [ ] Cột tên món và cột ghi chú đúng màu
- [ ] In thử hoặc xem trước bản in, chữ vẫn rõ
