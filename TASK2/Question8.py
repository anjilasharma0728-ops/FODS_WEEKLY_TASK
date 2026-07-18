list1 = input("Enter first list of numbers separated by spaces: ").split()
list2 = input("Enter second list of numbers separated by spaces: ").split()

numbers1 = []

for i in list1:
    numbers1.append(int(i))

numbers2 = []

for i in list2:
    numbers2.append(int(i))

merged = list(set(numbers1 + numbers2))
merged.sort()

print("Unique Sorted List:")
print(merged)