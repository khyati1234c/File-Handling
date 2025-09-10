f=open("JKV.txt","w")
f.write("an apple a day keeps the doctor away")
f.close()

f=open("JKV.txt","r")
print(f.read())
f.close()

f=open("JKV.txt","a")

f.write("\n the beautiful sky is the best thing to draw")
f.close()