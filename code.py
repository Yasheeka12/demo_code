nums = [1, 1, 2, 2, 3, 4, 4, 5]

new_list = []

for i in nums:
    if i not in new_list:
        new_list.append(i)

print("New length:", len(new_list))
print("List without duplicates:", new_list)