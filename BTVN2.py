"""
Giả sử: working_days = 0

Luồng chương trình:
if working_days == 0:
    print("CẢNH BÁO")

Sau khi in cảnh báo,
chương trình không tự dừng.

Nó vẫn tiếp tục chạy xuống dưới:
bonus_amount = working_days * 200000

Kết quả: bonus_amount = 0

Sau đó hệ thống vẫn gửi email: "Chúc mừng nhận được 0 VNĐ tiền thưởng!"

- NGUYÊN NHÂN LỖI
Trong vòng lặp, sau khi vào nhánh cảnh báo, không có lệnh điều hướng để bỏ qua phần còn lại.
Vì vậy: chương trình vẫn tiếp tục thực thi các dòng bên dưới.
Ta sẽ Sử dụng: continue
"""

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print(f"\n--- ĐANG XỬ LÝ NHÂN VIÊN SỐ {employee_number} ---")
    
    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng.\n Không xét duyệt thưởng.")
        continue

    bonus_amount = working_days * 200000

    print(f"-> Đã gửi Email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng!")
    print("----------------------------------------")

print("\nĐã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")