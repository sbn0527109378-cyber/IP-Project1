from reader import *


def counting_requests_by_ip(data):
    all_ips = [ips[1] for ips in data]
    return {row[1] : int(all_ips.count(row[1])) for row in data}
dict_of_counting_requests = counting_requests_by_ip(list_of_data)
