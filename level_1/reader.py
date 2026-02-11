

def return_list_of_lists(path1):
    with open(path1,"r") as log:
        return [line.strip().split(",") for line in log]
path = "C:\\Users\\SBN05\\PycharmProjects\\IP Project1\\network_traffic.log"
list_of_data = return_list_of_lists(path)