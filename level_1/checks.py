from reader import *

def get_ip_outside(data):
        return [line for line in data if not line[1].startswith(("192.168","10"))]
list_of_ip_outside = get_ip_outside(list_of_data)


def bigger_than_5000(data):
    return [line for line in data if int(line[-1]) > 5000]
list_of_bigger_than_5000 = bigger_than_5000(list_of_data)


def large_or_normal(data):
    return [[line[1]+" LARGE"] if int(line[-1]) > 5000 else [line[1] + " NORMAL"] for line in data]
new_list = large_or_normal(list_of_data)
print(new_list)