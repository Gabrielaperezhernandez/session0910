#We will open the file, and read from it
from ipaddress import ip_network

try:
    fd = open("text.txt")
    print("File opened")
    #we can use the read method
    print(fd.read())
    print("file read")
except FileNotFoundError:
    print("Sorry, file not found")

#another simpler way (more pythonic)
with open("text.txt", "r") as fd:
    print(fd.read())
    # the "r" in the second way means that it is for reading, if you write "w" it means you open it for writing
    # the first one doesn't have it because it doesn't need specifying, "r" is the default value. if you don't specify, the file will be opened for reading

#If file is too large to open, smarter way to read, line by line
with open("text.txt", "r") as fd:
    for line in fd:
        #print(line) - not ideal because it adds 2 enters each time
        #print(line, end="") #this way it doesn't add 2 enters (new lines each time)
        #print(line.strip()) #strip method removes new line at the end