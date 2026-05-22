class_room = int(input("Nhập vào số phòng học: "))

for room in range(1, class_room + 1):
    print(f"\n--- Phòng học {room} ---")

    number_row = int(input("Nhập vào số hàng ghế: "))
    number_seat = int(input("Nhập vào số ghế mỗi hàng: "))

    if number_row <= 0 or number_seat <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này.")
        continue 

    if number_row > 10 or number_seat > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu.")
        break

    print("Sơ đồ phòng học:")
    for i in range(number_row):
        for j in range(number_seat):
            print("*", end="")
        print()

# Input
# class_room: số phòng học cần nhập (int)
# number_row: số hàng ghế (int)
# number_seat: số ghế mỗi hàng (int)

# Output
# Thông báo lỗi nếu dữ liệu sai
# Sơ đồ phòng học bằng dấu * nếu dữ liệu hợp lệ

# 2. Giải pháp
# Dùng vòng lặp for để duyệt từng phòng học.
# Với mỗi phòng:
# Nhập số hàng và số ghế.
# Nếu hàng hoặc ghế ≤ 0 → bỏ qua phòng (continue)
# Nếu hàng hoặc ghế > 10 → dừng chương trình (break)
# Nếu hợp lệ → in sơ đồ bằng hai vòng lặp lồng nhau.

# 3. Thiết kế thuật toán
# Nhập số phòng học cần xử lý.

# Lặp qua từng phòng học từ 1 đến số phòng đã nhập.
# Với mỗi phòng:
# Nhập số hàng ghế và số ghế mỗi hàng.
# Kiểm tra dữ liệu hợp lệ:
# Nếu số hàng hoặc số ghế ≤ 0 → thông báo lỗi và bỏ qua phòng hiện tại.
# Nếu số hàng hoặc số ghế > 10 → thông báo phòng quá lớn và dừng toàn bộ chương trình.

# Nếu dữ liệu hợp lệ:
# In sơ đồ phòng học bằng cách tạo từng hàng ghế, mỗi hàng gồm số lượng dấu * tương ứng.
# Kết thúc chương trình sau khi xử lý xong tất cả phòng hoặc khi gặp phòng quá lớn.