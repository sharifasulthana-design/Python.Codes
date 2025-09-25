#write()
f=open("data.txt","w")
f.write("Hello Python!\n")
f.close()

#write()
f=open("hello.txt","w")
f.write("Hello Python!\n")
f.close()

f=open("hello.txt","r")
print(f.read(5))
f.close

#writelines()
f=open("sharifa.txt","w")
f.writelines(["Sharifa\n","18 Years\n","B+ Blood Group\n"])
f.close()

f=open("sulthana.text","w")
f.writelines(["read\n","first 5\n","characters\n"])
f.close()


#read()
f=open("sharifa.txt","r")
print(f.read(5))
f.close

f=open("sulthana.txt","r")
print(f.read(5))
f.close

#readline()
f=open("data.txt","r")
print(f.readline(1))
f.close()

f=open("sharifa.txt","r")
print(f.readline(3))
print(f.readline(2))
print(f.readline(1))
f.close()

#readlines()
f=open("sulthana.txt","r")
lines=f.readlines()
print(lines)
f.close

#Random Access File Operation
f=open("sharifa.txt","r")
print(f.read(5))
print(f.read(7))
print("Pointer at:",f.tell())
f.seek(0)
f.seek(3)
print(f.read(5))
f.close()