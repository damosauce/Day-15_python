with open("demo.txt")as fp:
    data=fp.read()
with open("demo1.txt") as f:
    data2=f.read()
data=data+"\n"
data=data+data2
print("Merging two files content:")
with open("merged.txt","w") as f1:
    f1.write(data)
