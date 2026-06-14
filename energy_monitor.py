import logging

logging.basicConfig(
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def show_devices(device_list):
    if len(device_list) == 0:
        print("\nHệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\n--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---")
    print(f"{'MÃ TB':<7} | {'VỊ TRÍ PHÂN XƯỞNG':<20} | {'CHỈ SỐ CŨ':<9} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI':<10}")
    print("-" * 65)
    for dev in device_list:
        print(f"{dev['id']:<7} | {dev['location']:<20} | {dev['old_index']:>9} | {dev['new_index']:>10} | {dev['status']:<10}")


def update_indices(device_list):
    print("\n--- CẬP NHẬT CHỈ SỐ ĐIỆN ---")
    device_id = input("Nhập mã thiết bị: ").strip()
    
    target_device = None
    for dev in device_list:
        if dev['id'] == device_id:
            target_device = dev
            break
            
    if target_device is None:
        print(f"[Lỗi] (ERR-E01): Mã thiết bị {device_id} không tồn tại trong danh sách hệ thống")
        return

    while True:
        try:
            old_idx = int(input("Nhập chỉ số cũ: "))
            new_idx = int(input("Nhập chỉ số mới: "))
            
            if old_idx < 0 or new_idx < 0:
                print("[Lỗi]: Chỉ số điện phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
                continue
                
            if new_idx < old_idx:
                print(f"[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_idx}). Vui lòng nhập lại!")
                continue
                
            target_device['old_index'] = old_idx
            target_device['new_index'] = new_idx
            print(f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới")
            break
        except ValueError:
            print("[Lỗi]: Chỉ số phải là số nguyên hợp lệ! Vui lòng nhập lại.")


def activate_overload_warning(device_list):
    print("\n--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---")
    device_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ").strip()
    
    target_device = None
    for dev in device_list:
        if dev['id'] == device_id:
            target_device = dev
            break
            
    if target_device is None:
        print("[Lỗi] (ERR-E01): Không tìm thấy mã thiết bị.")
        return

    consumption = target_device['new_index'] - target_device['old_index']
    print(f"Tìm thấy thiết bị tại: {target_device['location']} (Lượng tiêu thụ: {consumption} kWh)")

    if target_device['status'] == 'Overload':
        print(f"[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return

    if consumption > 5000:
        logging.warning(f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        target_device['status'] = 'Overload'
        print(f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print("[Thông báo]: Thiết bị hoạt động trong ngưỡng an toàn. Không kích hoạt cảnh báo.")


def calculate_energy_financials(device_list):
    total_consumption = 0
    for dev in device_list:
        total_consumption += (dev['new_index'] - dev['old_index'])
        
    unit_price = 3000
    total_before_discount = total_consumption * unit_price
    
    if total_consumption >= 50000:
        discount_rate = 0.03
    else:
        discount_rate = 0.0

    discount_amount = total_before_discount * discount_rate
    total_after_discount = total_before_discount - discount_amount
    
    return (total_consumption, int(discount_rate * 100), int(total_after_discount))


def display_financial_report(device_list):
    """Chức năng 4: Gọi hàm tính toán và hiển thị báo cáo tài chính"""
    total_consumption, discount_pct, final_cost = calculate_energy_financials(device_list)
    print("\n--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
    print(f"+ Tổng lượng điện tiêu thụ thực tế: {total_consumption:,} kWh")
    print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount_pct}%")
    print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {final_cost:,} VND")


def exit_program():
    """Chức năng 5: In lời chào tạm biệt trước khi thoát"""
    print("\nCảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!")
    print("[Chương trình kết thúc]")



devices = [
    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
]

while True:
    print("\n" + "="*20 + " SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN " + "="*20)
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
    print("3. Kích hoạt trạng thái cảnh báo quá tải")
    print("4. Tính tổng lượng điện & Chi phí năng lượng")
    print("5. Thoát chương trình")
    print("=" * 78)
    
    try:
        choice = int(input("Mời chọn chức năng (1-5): "))
    except ValueError:
        print("[Lỗi]: Vui lòng chỉ nhập số nguyên từ 1 đến 5!")
        continue

    match choice:
        case 1:
            show_devices(devices)
        case 2:
            update_indices(devices)
        case 3:
            activate_overload_warning(devices)
        case 4:
            display_financial_report(devices)
        case 5:
            exit_program()
            is_running = False
        case _:
            print("[Lỗi]: Lựa chọn không nằm trong phạm vi 1-5. Vui lòng chọn lại.")