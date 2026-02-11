from reader import *

def sensitive_port(data):
    return [line for line in data if line[3] in ("3389","23","22")]
all_sensitive_ports = sensitive_port(list_of_data)


