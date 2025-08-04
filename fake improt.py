
from faker import Faker
fake=Faker()
for i in range(10):
    print(fake.name(),fake.email(),fake.address())
    print("______________")

##converting Faker to CSV file
from faker import Faker
import csv
fake = Faker()
with open("Myfile4.csv", "w", newline='', encoding='utf-8') as Myfile:
    writer = csv.writer(Myfile)
    writer.writerow(["Name", "Email", "Address"])
    for i in range(10):
        writer.writerow([fake.name(), fake.email(), fake.address()])


##fack into the Excel
from faker import Faker
from openpyxl import Workbook
wb=Workbook()
ws=wb.active
ws.title="San"
fake=Faker()
ws["A1"]="Name"
ws["B1"]="Gmail"
ws["C1"]="Address"
for i in range(10):
    ws.append([fake.name(),fake.email(),fake.address()])
wb.save("Santu1.xlsx")


from openpyxl import load_workbook
wb=load_workbook("Santu1.xlsx")
ws=wb.active
for i in ws.iter_rows(values_only=True):
    print(i)

