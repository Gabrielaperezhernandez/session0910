a = [] #empty list!
a = [1, 2, 3, 4, 9]
print(a)
a = [True, [1, "Bob", -8.2], False, "Jamaica", 99.99] #5 in this list
print(a)
print(len(a)) # amount of items in the list

print(a[2])
a[2] = "No longer FALSE!" #list is mutable, whereas strings are not mutable
print(a)

print(a[::-1])
print(a[2::2])

print([1, 2, 3] + ["Bob", "Bob", "BOBOBOBOBO"]) # merging two lists into one list
print([2, 3, 9]*4)
a = ["Bob", "James", "Jane"]
for item in a: # iterate