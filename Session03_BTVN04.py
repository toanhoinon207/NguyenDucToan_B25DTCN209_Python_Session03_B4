while True:
    print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
    number_staff = int(input("Vui Lòng nhập số lượng nhân sự mới trong tháng này: "))
    if number_staff <= 0:
        print("[LỖI] Số Lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {number_staff} nhân sự mới!")
        print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
        break