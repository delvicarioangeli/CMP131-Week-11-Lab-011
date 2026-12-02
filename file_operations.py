#Angelina Del Vicario
#Week 11
#Lab 11
#Date 12/2/2026

text1 = input("Enter Content: ")

file = open ("notes.txt" , "w")
print("Original File:")
file.write(text1 + "\n")
file.close()

text2 = input("Enter more content: ")

file = open("notes.txt", "a")
file.write(text2 +"\n")
file.close()

file = open("notes.txt","r")
print("Updated File:")
print(file.read())
file.close()