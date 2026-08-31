#44. Program to sort (ascending and descending) a dictionary by value
my_dict = {'apple': 3, 'banana': 1, 'cherry': 2}

sorted_dict_asc = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print("Ascending order:", sorted_dict_asc)

sorted_dict_desc = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
print("Descending order:", sorted_dict_desc)