outputfile = open("output.txt", "w")
inputfile = open("demo1.txt", "r")
lines_seen_so_far = set()
print("Removing duplicate lines from file:")
for line in inputfile:
    if line not in lines_seen_so_far:
        outputfile.write(line)
        lines_seen_so_far.add(line)
inputfile.close()
outputfile.close()