ticket =[
    {"id":"TK001","document":"Khong dang nhap duoc app","name":"Nguyen Van A","time_process":30,"real_time":45}
]
def list_ticket(tickets):
    print("-------- TICKET ----------")
    print("Mã TK | Nội Dung Sự Cố | Khách hàng | Thời Gian Cam Kết | Thời Gian Thực Tế | Chênh Lệch | Trạng Thái SLA ")
    for t in tickets:
        time = t["real_time"] - t["time_process"]
        if time < 0:
            report = "Hoàn Hảo"
        elif time == 0:
            report = "Đạt Chuẩn"
        elif time > 1 and time < 20:
            report = "Cảnh Báo"
        else:
            report = "Nghiêm trọng"
        print(f"{t["id"]} | {t["document"]} | {t["name"]} | {t["time_process"]} | {t["real_time"]} | {time} | {report}")
def add_list(tickets):
    code = input("Nhập ID mới: ").strip().upper()
    if not code:
        print("Không Được để rỗng")
        return
    new_name = input("Nhập tên khách hàng: ").strip().title()
    if not new_name:
        print("Không được để trống")
        return
    new_document = input("Nhập Lỗi : ").strip()
    if not new_document:
        print("Lỗi không được để trống!")
        return
    try:
        new_time_process = int(input("Nhập thời gian xử lý: ").strip())
        new_real_time = int(input("Nhập thời gian thực tế: ").strip())
    except ValueError:
        print("Lỗi Đinh Dạng!")
        return
    new_time = new_real_time - new_time_process
    if new_time < 0:
        new_report = "Hoàn Hảo"
    elif new_time == 0:
        new_report = "Đạt Chuẩn"
    elif new_time > 1 and new_time < 20:
        new_report = "Cảnh Báo"
    else:
        new_report = "Nghiêm trọng"
def update_ticket(tickets):
    code = input("Nhập Id muốn thay đổi: ").strip()
    if not code:
        print("Không Được Bỏ Trống!")
    for t in tickets:
        if t["id"] == code:
            try:
                re_document = input("Nhập lên nội dung sự cố: ").strip()
                re_time_process = int(input("Nhập lại thời gian xử lý cam kết: ").strip())
                re_real_time = int(input("Nhập thời gian xử lý thực tế: ").strip())
            except ValueError:
                print("lỗi định dạng")
                return
            t["document"] = re_document
            t["time_process"] = re_time_process
            t["real_time"] = re_real_time
        print(f"Đã cập nhật lại ID - {code}")
def delete_ticket(tickets):
    code = input("Nhập Id muốn xóa: ").strip()
    if not code:
        print("Không Được Bỏ Trống!")
    for t in tickets:
        if t["id"]== code:
           choose = input("Bạn thực sự muốn xóa chứ(y or n): ").strip().lower()
           if choose == "y":
               tickets.remove(t)
def main():
    while True:
        print("""
1. Hiển thị danh sách ticket
2. Tiếp Nhận ticket mới
3. Cập nhật tiến độ xử lý
4. Xóa ticket khỏi hệ thống
5. Tìm kiếm yêu cầu hỗ trợ
6. Thống kê chất lượng dịch vụ
7. Phân loại trạng thái SLA tự động
8. Thoát chương trình
""")
        try:
            choice = int(input("Nhập Lựa chọn 1 --> 8 : "))
        except ValueError:
            print("Lỗi dịnh dạng")
            continue
        match choice:
            case 1:
                list_ticket(ticket)
            case 2:
                add_list(ticket)
            case 3:
                update_ticket(ticket)
            case 4:
                delete_ticket(ticket)
            case 5:
                
            case 8:
                print("Thoát chương trình!")
                break
            case _:
                print("Lỗi : chọn lại 1 - 8 ....")
main()