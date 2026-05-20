total_budget = 0;
print(" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
# Vòng lặp chạy 3 lần để nhập lượng cho 3 nhân viên
for emloyee_number in range(1, 4):
    print("Đang sử lí nhân viên số", emloyee_number)
    # Nhập mức lương
    salary = int(input("Nhập mức lương (VND): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: ",total_budget, "VND")