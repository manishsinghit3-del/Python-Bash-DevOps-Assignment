# 3. Write to a File
# 11.Write a program to create a text file and write some content to it, using file functions like open() and write().

file = open("data.txt", "w")
file.write("Hello, World!\n")
file.write("I Love Python!\n")
file.close()
print("Success: 'data.txt' file is created.")