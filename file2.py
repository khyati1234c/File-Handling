f=open("message.txt","w")
f.write("i love the beautiful sky .it is so beautiful")
f.close()

f=open("message.txt","r")
print(f.read())
f.close()
