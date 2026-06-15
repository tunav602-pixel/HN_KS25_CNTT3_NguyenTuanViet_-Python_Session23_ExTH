from data import data
from hrm_package import ui_display, attendance_logic, time_calc



def main():
    while True:
        try:
            choice = int(
                input("""
=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình 
================================================= 
Chọn chức năng (1-5):
    """)
            )
            if choice < 1 or choice > 5:
                print("Menu không tồn tại! ")

            match choice:
                case 1:
                    ui_display.display_records(data.attendance_book)

                case 2:
                    attendance_logic.clock_in(data.attendance_book)

                case 3:
                    attendance_logic.clock_out(data.attendance_book)

                case 4:
                    time_calc.evaluate_flex_time(data.attendance_book)

                case 5:
                    print("Cảm ơn bạn đã sử dụng hệ thống!")
                    break

        except ValueError:
            print("Dữ liệu không hợp lệ!")


main()
