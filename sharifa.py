#write()
f=open("hello.txt","w")
f.write("Hello Python!\n")
f.close()

f=open("hello.txt","r")
print(f.read(5))
f.close

