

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