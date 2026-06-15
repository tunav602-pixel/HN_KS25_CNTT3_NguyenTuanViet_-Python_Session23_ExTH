from hrm_package import index_list

def clock_in(data):
    input_id = input("Nhập mã nhân viên: ").strip().upper()
    input_name = input("Nhập tên nhân viên: ").strip().title()
    input_time = input("Nhập giờ vào (HH:MM): ").strip()

    data.append({"id": input_id, "name": input_name, "times": (input_time, None)})

def clock_out(data):
    input_id = input("Nhập mã nhân viên: ").strip().upper()

    index = index_list.data_id(input_id, data)
    if index == -1:
        print("Mã nhân viên không tồn tại hoặc chưa chấm công vào.")
        return
    
    input_name = data[index]["name"]
    input_time = input("Nhập giờ ra (HH:MM): ").strip()

    data[index]["times"] = (data[index]["times"][0], input_time)

    print(f'Thành công: Đã ghi nhận {input_name} chấm công ra lúc {input_time}!')