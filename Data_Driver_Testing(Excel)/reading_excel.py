import openpyxl

file = r"C:\Users\freda\Downloads\ClassExamples\ClassExamples\data.xlsx"
workbook = openpyxl.load_workbook(file)
sheet1 = workbook["Sheet1"]

rows = sheet1.max_row
cols = sheet1.max_column

for r in range(1, rows + 1):
    for c in range(1, cols + 1):
        print(sheet1.cell(r,c).value, end = '         ')
    print()