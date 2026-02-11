from reader import *

def get_ip_outside(data):
        return [line for line in data if not line[1].startswith(("192.168","10"))]
list_of_ip_outside = get_ip_outside(list_of_data)