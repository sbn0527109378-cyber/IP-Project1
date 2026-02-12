from checks import *
from config import *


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


def dict_suspicions(data):
    dict_of_suspicions_ip = {}
    ip_external = {ip[1] for ip in get_ip_outside(data)}
    port_sensitive = {ip[1] for ip in sensitive_port(data)}
    paket_large = {ip[1] for ip in bigger_than_5000(data)}
    night = {ip[1] for ip in activity_night(data)}
    for line in data:
        list_of_suspicions = []
        if line[1] in ip_external:
            list_of_suspicions.append("IP_EXTERNAL")
        if line[1] in port_sensitive:
            list_of_suspicions.append("PORT_SENSITIVE")
        if line[1] in paket_large:
            list_of_suspicions.append("PACKET_LARGE")
        if line[1] in night:
            list_of_suspicions.append("ACTIVITY_NIGHT")
        if list_of_suspicions:
            dict_of_suspicions_ip[line[1]] = list_of_suspicions
    return dict_of_suspicions_ip
dict_of_suspicions = dict_suspicions(list_of_data)

def filtering_the_suspicion_dict(dict_of_suspicion):
    return {ip:dict_of_suspicion[ip] for ip in dict_of_suspicion if len(dict_of_suspicion[ip]) >= 2}
suspicion_dict = filtering_the_suspicion_dict(dict_of_suspicions)