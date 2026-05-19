from datetime import datetime

name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh: "))
ill_days = int(input("Nhập số ngày bị bệnh: "))
temp = float(input("Nhập nhiệt độ cơ thể: "))
cost = float(input("Nhập chi phí khám: "))

current_year = datetime.now().year

if name == "":
    print("Lỗi: Tên không được để trống")
    exit()

if birth_year < 1900 or birth_year > current_year:
    print("Lỗi: Năm sinh không hợp lệ")
    exit()

if ill_days < 0:
    print("Lỗi: Số ngày bị bệnh không hợp lệ")
    exit()

if temp < 30 or temp > 45:
    print("Lỗi: Nhiệt độ không hợp lệ")
    exit()

if cost <= 0:
    print("Lỗi: Chi phí khám không hợp lệ")
    exit()

age = current_year - birth_year
surcharge = cost * 0.1
total = cost + surcharge

if temp > 38 and ill_days > 3:
    state = "Nguy hiểm"
elif temp > 38:
    state = "Sốt cao"
elif temp > 37.5:
    state = "Sốt nhẹ"
else:
    state = "Bình thường"

if state == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

Rate = "Cao" if total > 500000 else "Thấp"

print("\n===== KẾT QUẢ =====")
print("Tên bệnh nhân:", name)
print("Tuổi:", age)
print("Phụ phí:", surcharge)
print("Tổng chi phí:", total)
print("Tình trạng sức khỏe:", state)
print("Mức độ ưu tiên:", priority)
print("Mức chi phí:", Rate)