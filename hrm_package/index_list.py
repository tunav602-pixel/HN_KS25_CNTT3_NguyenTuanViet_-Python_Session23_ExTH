def data_id(input_id, data):
    list_id = [record["id"] for record in data]
    if input_id in list_id:
        return list_id.index(input_id)
    else:
        return -1