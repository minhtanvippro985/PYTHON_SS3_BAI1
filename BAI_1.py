print("----- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ----")

total_budget = 0 
for employee_number in range(1,4):


    print("Đang xử lý nhân viên số" , employee_number)
    salary = int(input("Nhập mức lương (VND) : "))

    total_budget = total_budget + salary


print(f"Ket quả tổng ngân sách cần chuẩn bị là {total_budget} VNĐ")

# khi đặt total_budget = 0 vào trong vòng lặp , mỗi lần lặp thì biến tổng sẽ bị đặt lại = 0 ,
# khi sửa total_budget phải được đặt ra ngoài