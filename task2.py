
text = input("Enter some text to write into output.txt: ")

with open("output.txt", "w") as file:
    file.write(text + "\n") 


extra = input("Enter additional text to append: ")

with open("output.txt", "a") as file:
    file.write(extra + "\n")  

print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    print(file.read())
