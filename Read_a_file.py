# 4. Read from a File
# 12.	Open the file in read mode and use file.read() to read and display its content.

file = open("data.txt", "r")
content = file.read()
file.close()
print(content)