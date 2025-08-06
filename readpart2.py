file = open('Codingal.txt','r')
print("Read first line of file")
print(file.readline())
file.close()

file = open('Codingal.txt','r')
print("Read multiple lines of file")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()


file = open('Codingal.txt','r')
print("Looping through the lines")
for line in file:
    print(line)
file.close()
