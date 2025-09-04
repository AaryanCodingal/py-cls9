#empty dictionary
my_dict = {}

#dictionary with integer keys
my_dict = {1: 'apple', 2: 'ball'}

#dictionary with mixed keys
my_dict = {'name': 'John', 1: [2,4,3] }
my_dict = {'name': 'John', 'age': 27 }

#output Jack
print(my_dict['name'])
print(my_dict.get('age'))

#update value
my_dict['age'] = 27
print(my_dict)

#add item
my_dict['address'] = 'downtown'
print(my_dict)

#remove particular element
my_dict.pop('age')
print(my_dict)

#remove all elements
my_dict.clear
print(my_dict)