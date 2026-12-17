---
name: cocktail-menu-rd
description: Quy trình R&D menu cocktail và xuất bộ file vận hành 4 tab (menu khách, recipe spec, order list, batch prep SOP). Dùng khi người dùng muốn lên menu guest shift, event, brand activation, menu mùa, làm list mua hàng hoặc batch prep cho bar, hoặc chỉnh sửa một file menu đã làm, kể cả khi họ chỉ nói "làm menu" hay đưa vài ý tưởng món.
---

# Cocktail Menu R&D

Trả lời bằng tiếng Việt, thẳng và gọn. Tài liệu cho khách và SOP theo ngôn ngữ của event.

## 1. Hỏi trước khi làm
1. **Menu dùng ở quốc gia / thành phố nào?** Đây là câu bắt buộc: nguyên liệu phải tìm được ở đó.
2. Guest shift chạy một lần, hay menu dùng lâu dài?
3. Mấy món, **mỗi món bao nhiêu ly**? Thiếu số ly thì để công thức chờ số, không tự tính lượng mua.
4. Spirit nền / portfolio bắt buộc, thiết bị có sẵn (ví dụ bình CO2), nơi phục vụ.

Câu trả lời ngắn kiểu "15" dễ hiểu nhầm (mỗi món, tổng ly, hay số món). Hỏi lại một câu.

## 2. Công thức
- Kiểm tra cân bằng từng món: đủ chua, ngọt, pha loãng. Một Margarita thiếu citrus là lỗi từng xảy ra.
- Tách rõ cách tạo gas: top soda khác với nạp CO2 cả ly.
- Nguyên liệu làm homemade được thì đưa **2 phương án**: A homemade, B mua sẵn hoặc làm tối giản.
- Event chạy một lần thì ưu tiên B. Người dùng chọn giữ homemade thì theo họ, B chỉ là dự phòng và không tính vào tiền mua.
- Đổi sang hàng mua sẵn là đổi độ ngọt, chua, độ trong: tính lại công thức và ghi "chưa test".
- Không bịa giá, hạn dùng, ABV, hiệu suất ép. Ước tính thì ghi rõ là ước tính.

Thông số kỹ thuật và công thức nháp: `references/cong-thuc-va-ky-thuat.md`.

## 3. Nguyên liệu
Tìm trên web theo thành phố đã hỏi. Ghi tiêu chuẩn mua (loại, mức rang, thành phần, quy cách, nơi bán, giá niêm yết), không chỉ ghi tên như "oolong". Nói rõ là chưa nếm. Nguyên liệu người dùng bảo ở đâu cũng có thì không cần research.
Ghi chú đã tìm cho TP.HCM: `references/nguyen-lieu-hcm.md`.

## 4. File 4 tab
Người dùng có template đã chốt thì theo đúng template đó.

| Tab | Nội dung |
|---|---|
| Menu Design Card | Tên, Ingredients, Taste Notes (3 từ khóa), Description (1 câu) |
| Cocktail Operations | Base spirit, modifier, How to, bảo quản |
| Order List & Inventory Prep | Ô nhập số ly và giả định, công thức tính lượng mua, chú thích viết tắt |
| Batch Prep SOP | Bảng tổng, từng batch, checklist QC |

- Ingredients cho khách: tối giản, gợi hình, bỏ thứ khách không cần biết (saline, nước lọc). Đưa 3 option để chọn. Cảnh báo dị ứng luôn giữ.
- Ký hiệu D1, D2, D3 giữ nguyên và có bảng chú thích. Không tự đổi thành tên món.
- Bảng màu mặc định: header `#111418`, chữ header và vạch nhấn `#C6F432`, dòng xen kẽ `#F2F4F5` / trắng, cột ghi chú `#EEFBC0`, chữ `#111418`. Áp bằng `scripts/apply_palette.py`.

## 5. Kiểm tra trước khi gửi
1. Recalculate, không còn lỗi công thức.
2. **Lượng trong batch SOP phải khớp order list.** Batch làm dư (ví dụ 18 ly cho 15 ly bán) thì lượng mua phải đủ cho cả mẻ dư.
3. Render ra ảnh, xem dòng bị cắt chữ.
4. Sau mỗi lần sửa, soát các chỗ phụ thuộc: menu khách, spec, order list, SOP, chú thích.

Lịch sử lỗi và phản hồi: `references/bai-hoc.md`.
