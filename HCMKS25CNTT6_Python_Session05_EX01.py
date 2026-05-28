branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

print(result)



# Cách duyệt này khiến báo cáo không hợp lệ bởi vì for month, for branch nó sẽ chạy hết tất cả doanh thu tháng 1 của tất cả chi nhánh
# Làm cho những thông tin của các chi nhánh nó bị tách ra 
# Theo nghiệp vụ vòng lặp bên ngoài nên duyệt theo chi nhánh, để gom dữ liệu cho từng chi nhánh trước
# Vòng lặp bên trong duyệt theo tháng, vì mỗi chi nhánh sẽ có doanh thu của nhiều tháng 

# Sửa code 
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1, month_count + 1):
    result += f"\n=== Chi nhánh {branch} ===\n"
    for month in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

print(result)