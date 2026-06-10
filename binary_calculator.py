def binary_calculator():
    print("Be Bit Mashin Hesab Khoshamadid!")
    print("Lotfan 2 Add Binary Va 1 Amalgar Mesle - ya + Vared Konid")
    
    # ورودی از کاربر گرفته می‌شود
    binary1 = input("Add Aval (Binary): ")
    operator = input("Amalgar (+ or -): ")
    binary2 = input("Add Dovom (Binary): ")

    # تبدیل باینری به دسیمال
    try:
        decimal1 = int(binary1, 2)
        decimal2 = int(binary2, 2)
    except ValueError:
        print("Vorudi Namotabar")
        return

    # محاسبه و نمایش نتیجه
    result = decimal1 + decimal2 if operator == '+' else decimal1 - decimal2
    binary_result = bin(result)[2:]  # حذف پیشوند "0b"
    
    print(f"\n Natije: {binary1} {operator} {binary2} = {binary_result}")

# اجرای برنامه
if __name__ == "__main__":
    binary_calculator()
