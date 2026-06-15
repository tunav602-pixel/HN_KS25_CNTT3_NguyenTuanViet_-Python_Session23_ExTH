
from datetime import datetime as dt, timedelta as td

def evaluate_flex_time(attendance_book):
    limit_in = dt.strptime("10:00", "%H:%M")
    required_duration = td(hours=9)

    for record in attendance_book:
        emp_id = record.get("id", "<no-id>")
        times = record.get("times", (None, None))
        in_time_str, out_time_str = times

        if not in_time_str or not out_time_str:

            if in_time_str and not out_time_str:
                print(f"{emp_id} - Đang làm việc: Chưa chấm công ra.")
            else:
                print(f"{emp_id} - Chưa đủ dữ liệu chấm công.")
            continue

        try:
            in_dt = dt.strptime(in_time_str.strip(), "%H:%M")
            out_dt = dt.strptime(out_time_str.strip(), "%H:%M")
        except ValueError:
            print(f"{emp_id} - Lỗi định dạng giờ (expected HH:MM).")
            continue

        if in_dt > limit_in:
            print(f"{emp_id} - Vi phạm: Đến muộn quá 90 phút.")
            continue

        duration = out_dt - in_dt
        if duration < required_duration:
            print(f"{emp_id} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{emp_id} - Hợp lệ: Hoàn thành ca làm việc.")
