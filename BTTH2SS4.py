total_price = 0
count = 0
for i in range(1,8):
    price = int(input(f"Nhập doanh thu Ngày {i}: "))
    total_price = total_price + price 

    if price >= 5000000: 
        count = count + 1 

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_price} VND")
print(f"Doanh thu trung bình mỗi ngày: {total_price / 7 } VND")
print(f"Số ngày đạt mục tiêu: {count} ngày")