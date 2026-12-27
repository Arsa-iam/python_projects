# Today, is realy hard day
#1. "w" = write (create or overwrite)
with open("savings.txt", "w",
encoding="utf-8") as file:
    file.write("Month 1: 400\n")
    file.write("Month 2: 800\n")



#2. "a" = append (add to the end)
with open("savings.txt", "a", encoding="utf-8") as file:
    file.write("Month 3: 1200\n")



#3. "r"b= read
print("File content:")
with open("savings.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())