branch_names = [
    "Highlands Nhà Thờ", 
    "Highlands Bà Triệu", 
    "Highlands Nguyễn Du", 
    "Highlands Landmark 81", 
    "Highlands Trần Hưng Đạo"
]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    choose = input("Nhập lựa chọn của bạn (1-4): ")
    
    if choose == "1":
        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        print(f"{'Tên Chi Nhánh'} | {'Doanh Thu (VNĐ)'} | {'Trạng Thái'}")
        
        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"
            print(f"{branch_names[i]} | {daily_revenues[i]} | {status}")
            
        total_revenue = sum(daily_revenues)
        print(f"Tổng doanh toàn vùng: {total_revenue:,} VNĐ")
        
    elif choose == "2":
        max_revenue = max(daily_revenues)
        max_index = daily_revenues.index(max_revenue)
        
        min_revenue = min(daily_revenues)
        min_index = daily_revenues.index(min_revenue)
        
        print("\n--- THỐNG KÊ CAO NHẤT / THẤP NHẤT ---")
        print(f"- Cơ sở có doanh thu cao nhất: {branch_names[max_index]} ({max_revenue} VNĐ)")
        print(f"- Cơ sở có doanh thu thấp nhất: {branch_names[min_index]} ({min_revenue} VNĐ)")
        
    elif choose == "3":
        failed_branches = []
        
        for i in range(len(target_achieved)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])
                
        print("\n--- DANH SÁCH CƠ SỞ KÉM ---")
        print("Cấu trúc danh sách failed_branches phục vụ nhân sự:")
        print(failed_branches)
        
    elif choose == "4":
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break
        
    else:
        print("\nLựa chọn không hợp lệ! Vui lòng nhập lại từ 1 đến 4.")
