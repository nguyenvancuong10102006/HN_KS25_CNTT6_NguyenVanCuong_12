don_hang =[
    {"id": "OD001", "name": "Tran Minh Cuong", "gia_tri": "1500000", "khoang_cach": "25"}
]

def chi_phi(khoang_cach):
    if khoang_cach < 5:
        chi_phi = 15
        van_chuyen = "Nội thành"
    elif khoang_cach <15:
        chi_phi = 25
        van_chuyen = "Nội vùng"
    elif khoang_cach < 50:
        chi_phi = 40
        van_chuyen = "Đường dài"
    else:
        chi_phi = 80
        van_chuyen = "Hỏa tốc liên tỉnh" 
    return chi_phi, van_chuyen



def display():
    print("==================================== HIỂN THỊ DANH SÁCH ĐƠN HÀNG =======================================")
    print(f"{"ID" :<5}| {"Tên" :<20}| {"Giá trị" :<10}| {"Khoảng cách" :<10}| {"Chi Phí" :<10}| {"Tổng tiền" :<10}| {"Tuyến vận chuyển" :<20}")
    for i in don_hang:

        print(f"{i['id'] :<5}| {i['name'] :<20}| {i['gia_tri'] :<10}| {i['khoang_cach'] :<10}|")

def tiep_nhan():
    id = input("Vui lòng nhập vào mã của bạn: ")
    if not id:
        print("yêu cầu không được rỗng...!")
        return
    for i in don_hang:
        while True:
            if i['id'] == id:
                print("id đã bị trùng vui lòng nhập lại...!")
            else:
                break
    name = input("Vui lòng nhập vào tên của bạn: ").strip().upper()
    while True:
        try:
            gia_tri = float(input("Vui lòng nhập vào giá trị đơn hàng: "))
            khoang_cach = float(input("Vui lòng nhập vào khoảng cách giao hàng: "))
            if gia_tri < 0 and khoang_cach < 0:
                print("Lỗi chương trình. Yêu cầu nhập lại...!")
            else:
                break
        except ValueError:
            print("Lỗi chương trình ")
    
    don_hang.append({
        "id": id,
        "name": name,
        "gia_tri": gia_tri,

    })

    print(f"đã thêm sinh viên {id} vào danh sách")
def menu():
    while True:
        print('''
        1. Hiển thị danh sách đơn hàng
        2. Tiếp nhận đơn hàng
        3. Cập nhật thông tin đơn hàng
        4. Hủy đơn hàng
        5. Tìm kiếm đơn hàng
        6. Thống kê phân loại tuyến giao
        7. Định phí và phân tuyến tự động
        7. Thoát
            ''')
        
        choice = input("Vui lòng nhập vào yêu cầu của bạn: ")

        if choice == "1":
            display()
        elif choice == "2":
            tiep_nhan()
        elif choice == "8":
            print("Thoát chương trình...!")
            break
        else:
            print("Yêu cầu bạn nhập không nằm trong chương tình")

menu()