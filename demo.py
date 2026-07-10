metadata = {
    'author': 'John Doe',
    'date_created': '2023-10-26',
    'version': '1.0',
    'version': '2.0',
    'version': '3.0',
    'internal_notes': 'Sensitive information',
    'internal_notes': 'Sensitive node',
    'st': {
        'str': 'fddf'
    },
    'st': {
        'str': 'fdlkfdkl'
    },
    'a': 99
}

# print(metadata)

list = ['EVEN' if x % 2 == 0 else 'ODD' for x in range(1, 21)]
print(list)

square_dict = {x: 44 for x in range(1, 6)}
square_dict = {x: x+1 for x in range(1, 6)}
print(square_dict)


unique_evens = {'EVEN' if x % 2 == 0 else 'ODD' for x in range(10)}
# Output: {0, 2, 4, 6, 8}
print(unique_evens)

# even_generator = (x for x in range(10) if x % 2 == 0)
# # This creates a generator object; elements are generated on demand when iterated.
# for num in even_generator:
#     print(num)


filtered_list = [i for i in range(1, 51) if i % 2 == 0 and i % 3 == 0]
a = 1
print(a.__sizeof__())
