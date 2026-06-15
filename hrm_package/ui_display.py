from tabulate import tabulate


def display_records(student_records):
    print("--- BẢNG CHẤM CÔNG ---")
    print("Mã NV | Tên Nhân Viên         | Giờ Vào | Giờ Ra")
    print("-----------------------------------------------")
    # for record in student_records:
    #     print(f"{record['id']:<6} | {record['name']:<20} | {record['times'][0]:<7} | {str(record['times'][1]):<6}")

    table = [
        [record["id"], record["name"], record["times"][0], record["times"][1] if None else "Đang làm việc"]
        for record in student_records
    ]
    print(
        tabulate(
            table,
            headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"],
        )
    )
