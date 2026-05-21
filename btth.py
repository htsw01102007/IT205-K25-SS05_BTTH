amount = int(input("Nhập số lượng nhân viên: "))
for i in range(amount):
    name = input("Nhập tên nhân viên: ")
    days = int(input("Nhập số ngày làm: "))
    if days < 0 and days > 22:
        print("Dữ liệu không hợp lệ")
        continue
    elif days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        break
    else:
        star = ""
        for i in range(days):
            star += "*"
        print(f"{name}: {star}")
    if days >= 18:
        print("Làm việc chăm chỉ")
    elif days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")