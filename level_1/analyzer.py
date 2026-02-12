from reader import *


def counting_requests_by_ip(data):
    all_ips = [ips[1] for ips in data]
    return {row[1] : int(all_ips.count(row[1])) for row in data}
dict_of_counting_requests = counting_requests_by_ip(list_of_data)


def mapping_port_to_protocol(data):
    return {int(row[3]) : row[4] for row in data}
dict_of_mapping_port = mapping_port_to_protocol(list_of_data)


def activity_night(data):
    return [line for line in data if ((line[0].split())[1].split(":"))[0] in ("00","01","02","03","04","05")]
list_of_data_activity_night = activity_night(list_of_data)
print(list_of_data_activity_night)
