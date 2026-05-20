print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:
    so_luong = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    # Kiểm tra Edge Cases: Nếu số lượng nhỏ hơn hoặc bằng 0 (Bẫy số 0 và số âm)
    if so_luong <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
        print() # In ra dòng trống để giãn cách các lần nhập cho dễ nhìn
    else:
        # Nếu số lượng lớn hơn 0 (Dữ liệu hợp lệ)
        # In thông báo thành công và thoát khỏi vòng lặp bằng lệnh break
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {so_luong} nhân sự mới!")
        break
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")

