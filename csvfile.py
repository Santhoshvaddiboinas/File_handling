import csv
with open("Myfile3.csv","w",newline="")as Myfile:
    writer=csv.writer(Myfile)
    writer.writerow(["Name","Email","Address"])
    Data=[["santhosh","Vaddiboinas@gmail.com","Padamati kambhmapadu"],["anil","Anil@gmail.com","adefrgt"]]
    for i in Data:
        writer.writerow(i)


#### Reading CSV file
import csv
with open("Myfile3.csv","r")as Myfile:
    print(Myfile.read())



with open("Myfile3.csv", "a", newline='', encoding='utf-8') as Myfile1:
    with open("myfile2.txt", "r") as Myfile:
        lines = Myfile.readlines()
        writer = csv.writer(Myfile1)
        for line in lines:
            fields = line.split(",")# Split on comma
            writer.writerow(fields)