# =====================================
# (1) PHÂN TÍCH & THIẾT KẾ
# =====================================

# Input:
# - employee_id -> string
# - employee_name -> string
# - department_name -> string

# Output:
# - Phiếu hồ sơ nhân sự điện tử
# - Hoặc cảnh báo lỗi nếu dữ liệu không hợp lệ

# Giải pháp:
# - Dùng vòng lặp for chạy 3 lần
# - Kiểm tra dữ liệu bằng if
# - Dùng strip() để loại khoảng trắng
# - Nếu hợp lệ -> in phiếu
# - Nếu lỗi -> báo lỗi

# Pseudocode:
#
# Lặp 3 lần:
#     Nhập mã nhân viên
#     Nhập họ tên
#     Nhập phòng ban
#
#     Nếu mã hoặc tên rỗng
#         Báo lỗi
#
#     Ngược lại
#         In phiếu hồ sơ
#
# Kết thúc chương trình

# =====================================
# (2) SOURCE CODE
# =====================================

print("=== HỆ THỐNG NHẬP LIỆU NHÂN SỰ ===")

# Vòng lặp nhập 3 nhân viên
for employee_number in range(1, 4):

    print("\n--- Nhân viên số", employee_number, "---")

    # Nhập mã nhân viên
    employee_id = input("Nhập mã nhân viên: ")

    # Nhập họ tên
    employee_name = input("Nhập họ tên nhân viên: ")

    # Nhập phòng ban
    department_name = input("Nhập phòng ban: ")

    # Kiểm tra dữ liệu rỗng hoặc khoảng trắng
    if employee_id.strip() == "" or employee_name.strip() == "":

        print("LỖI: Mã nhân viên hoặc Họ tên không hợp lệ!")

    else:

        # In hồ sơ điện tử
        print("\n===== HỒ SƠ NHÂN SỰ =====")

        print("Mã nhân viên:", employee_id)

        print("Họ tên:", employee_name)

        print("Phòng ban:", department_name)

        print("==========================")

# Kết thúc chương trình
print("\nĐã hoàn tất onboarding cho 3 nhân viên!")