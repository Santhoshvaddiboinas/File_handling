from openpyxl import Workbook
wb=Workbook()
ws=wb.active
ws.title="santhosh"
ws["A1"]="Name"
ws["B1"]="Age"
ws["C1"]="Depart"
data = [("Alice", 25, "IT"), ("Bob", 30, "HR"), ("Carol", 28, "Finance")]
for row in data:
    ws.append(row)
wb.save("santhu.xlsx")


#read file
from openpyxl import load_workbook
wb = load_workbook("santhu.xlsx")
ws = wb.active
for row in ws.iter_rows(values_only=True):
    print(row)


#conver Excel to txt
from openpyxl import load_workbook
with open("Myfile12.txt","w")as   Myfile:
    wb=load_workbook("Santu1.xlsx")
    ws=wb.active
    for i in ws.iter_rows(values_only=True):
        for a in i:
            Myfile.write(a)


