from reader import *

def get_ip_outside(path1):
    with open(path1, "r") as log:
        return [line.strip().split(",") for line in log if not line.strip().split(",")[1].startswith(("192.168","10"))]
list_of_ip_outside = get_ip_outside(path)