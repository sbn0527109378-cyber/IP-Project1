

def return_list_of_lists(path):
    data = []
    with open(path,"r") as log:
        for line in log:
            data.append(list(line.split()))
    return data
list_of_data = return_list_of_lists("C:\\Users\\SBN05\\PycharmProjects\\IP Project\\network_traffic.log")