newfile=open("demo1.txt", "x")
newfile.close()
import os
print("Checking if file exists or not:")
if os.path.exists("demo1.txt"):
    print("File exists")
else:
    print("File does not exist")
myfile=open("demo1.txt","w")
myfile.write("Cats are very playful animals.")
myfile.close()
os.remove("demo1.txt")