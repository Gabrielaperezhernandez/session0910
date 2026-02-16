a = [1, 2, 3]
a.append("John")
a.append("Doe")
print(a)

string = "Hello World"
new_string = string.upper()
print(new_string)

a = [1, 2, 3]
a.append(17)
a = a.append(4) #wrong because with lists we don't need a new list to modify the old one.

#extend is same as +
a1 = [1, 2, 3]
a2 = [4, 5, 6]
a2.extend(a1)
print(a2)
a2.sort()
print(a2)

#can also use reverse=True
a1 = [1, 2, 3]
a2 = [4, 5, 6]
a2.extend(a1)
print(a2)
a2.sort(reverse=True)
print(a2)


