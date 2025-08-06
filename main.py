file = open('Codingal.txt','r')
print(file.read())
file.close()

file= open('Codingal.txt','r')
print("Read in Parts ")
print(file.read(8))
file.close()

file= open('Codingal.txt','a')
file.write("Hi I am Penguine I am 10 years old")
file.close()
