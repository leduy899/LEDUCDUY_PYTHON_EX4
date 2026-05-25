order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-4): ").strip()
    
    if choice not in ['1', '2', '3', '4']:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    if choice == '1':
        if not order_list:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
                
    elif choice == '2':
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            
            sub_choice = input("Chọn chức năng cập nhật (1-4): ").strip()
            
            if sub_choice == '1':
                code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái: ").strip().upper()
                new_order = f"{code} - {status}"
                order_list.append(new_order)
                print("Đã thêm đơn hàng thành công!")
                
            elif sub_choice in ['2', '3']:
                pos_input = input("Nhập vị trí đơn hàng: ").strip()
                
                if not pos_input.isdigit():
                    print("Vị trí không hợp lệ!")
                else:
                    pos = int(pos_input)
                    if pos < 1 or pos > len(order_list):
                        print("Không tồn tại đơn hàng ở vị trí này!")
                    else:
                        real_index = pos - 1
                        
                        if sub_choice == '2':
                            code = input("Nhập mã đơn hàng mới: ").strip().upper()
                            status = input("Nhập trạng thái mới: ").strip().upper()
                            order_list[real_index] = f"{code} - {status}"
                            print("Đã cập nhật đơn hàng thành công!")
                        elif sub_choice == '3':
                            deleted_order = order_list.pop(real_index)
                            print(f"Đã xóa đơn hàng: {deleted_order}")
                            
            elif sub_choice == '4':
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                
    elif choice == '3':
        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0
        
        for order in order_list:
            parts = order.split(" - ")
            if len(parts) == 2:
                status = parts[1].strip()
                if status == "PENDING":
                    pending += 1
                elif status == "DELIVERING":
                    delivering += 1
                elif status == "COMPLETED":
                    completed += 1
                elif status == "CANCELLED":
                    cancelled += 1
                    
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending}")
        print(f"DELIVERING: {delivering}")
        print(f"COMPLETED: {completed}")
        print(f"CANCELLED: {cancelled}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
        
    elif choice == '4':
        print("Thoát chương trình")
        break