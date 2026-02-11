

def return_list_of_lists(path):
    data = []
    with open(path,"r") as log:
        for line in log:
            data.append(list(line.strip().split(",")))
    return data
list_of_data = return_list_of_lists("C:\\Users\\SBN05\\PycharmProjects\\IP Project1\\network_traffic.log")
print(list_of_data)


