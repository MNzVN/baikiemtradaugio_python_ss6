# Câu 1
price = float(input("Nhập đơn giá: "))
unit = int(input("Nhập số lượng mua: "))

total_price = price * unit
if(total_price>=1000000):
    total_price = total_price - (total_price*0.1)

print(f"Số tiền phải thanh toán là {total_price} VND")

# Câu 2
password = "123456"

for i in range(3):
    password_login = input("vui nhập nhập mật khẩu: ")
    if(password_login == password):
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")

if(password_login != password):
    print("Tài khoản đã bị khóa!")

# Câu 3
total_products = 0
box = 0
while True:
    unit = int(input("Nhập số lượng sản phẩm của thùng: "))
    if(unit < 0):
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    if(unit == 0):
        break
    total_products += unit
    box += 1
print(f"Tổng số thùng hàng hợp lệ đã đếm: {box}")
print(f"Tổng số lượng sản phẩm thu được: {total_products}")