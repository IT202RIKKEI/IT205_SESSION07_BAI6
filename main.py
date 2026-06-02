

raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    try:
        choice = int(input("""===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): """))

        if choice < 1 or choice > 4:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-4!")
            continue
        
        # tách tên
        splits_information = raw_input.strip().title().split(";")
        
        match choice:
            case 1:
                print(raw_input)
            case 2:
                
                calculate_age = 2026 - int(splits_information[1])
                
                print(f"Họ và tên: {splits_information[0].strip()} - Tuổi: {calculate_age}")
            case 3:
                # tạo email tự động
                name_parts = splits_information[0].lower().split(" ")
                last_name = name_parts[0][0]
                middle_name = name_parts[1][0]
                first_name = name_parts[2]
                
                
                email = f"{last_name}{middle_name}{first_name}@company.com"
                
                birth_year = splits_information[1].strip()
                
                # Id tự đonog
                auto_id = f"{first_name}{birth_year[-2:]}"

                print("=" * 40)
                print("        THẺ THÀNH VIÊN MỚI")
                print("=" * 40)

                print(f"Họ và tên : {splits_information[0].strip()}")
                print(f"Mã ID     : {auto_id}")
                print(f"Email     : {email}")

                print("=" * 40)
            case 4:
                print("Đã thoát chương trình.")
                break

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
        
# 1. Phân tích Input/Output

# Input:
# - Dữ liệu gốc là một chuỗi str:
#   "   nGuyen vaN aN  ;  2004   "
# - Chuỗi gồm 2 phần, ngăn cách bởi dấu ;
#   + Họ và tên thành viên
#   + Năm sinh

# Output:
# - Chức năng 1: Hiển thị chuỗi dữ liệu gốc.
# - Chức năng 2: Hiển thị họ tên đã chuẩn hóa và tuổi.
# - Chức năng 3: Tạo thẻ thành viên mới gồm:
#   + Họ và tên
#   + Mã ID
#   + Email
# - Chức năng 4: Thoát chương trình.

# 2. Đề xuất giải pháp

# - Dùng strip() để xóa khoảng trắng thừa đầu và cuối chuỗi.
# - Dùng split(";") để tách họ tên và năm sinh.
# - Dùng title() để chuẩn hóa họ tên.
# - Dùng int() để chuyển năm sinh sang số nguyên khi tính tuổi.
# - Dùng split() để tách họ, tên đệm và tên chính.
# - Dùng slicing [-2:] để lấy 2 số cuối của năm sinh.
# - Dùng f-string để tạo email và mã ID.

# 3. Thiết kế thuật toán

# Bước 1: Khai báo chuỗi dữ liệu gốc.
# Bước 2: Hiển thị menu gồm 4 chức năng.
# Bước 3: Người dùng nhập lựa chọn.
# Bước 4: Nếu chọn 1, in chuỗi dữ liệu gốc.
# Bước 5: Nếu chọn 2:
#   - Tách dữ liệu bằng dấu ;
#   - Chuẩn hóa họ tên
#   - Tính tuổi = 2026 - năm sinh
#   - In kết quả.
# Bước 6: Nếu chọn 3:
#   - Tách họ tên thành từng phần
#   - Lấy chữ cái đầu của họ
#   - Lấy chữ cái đầu của tên đệm
#   - Lấy tên chính
#   - Tạo email dạng: nvan@company.com
#   - Tạo mã ID dạng: AN04
#   - In thẻ thành viên.
# Bước 7: Nếu chọn 4, kết thúc chương trình.
# Bước 8: Nếu nhập sai, báo lỗi và yêu cầu nhập lại.