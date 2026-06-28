#!/usr/bin/env python3

try:
    number = int(input("Nhập một số nguyên dương: "))
except ValueError:
    print("Vui lòng nhập số nguyên dương")
    raise SystemExit(1)

if number <= 0:
    print("Vui lòng nhập số nguyên dương")
else:
    digit_sum = 0
    while number > 0:
        digit_sum += number % 10
        number //= 10

    print(f"Tổng các chữ số là: {digit_sum}")
