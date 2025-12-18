import openpyxl

# To write the same data in all the rows and columns
file = r'C:\Users\freda\Downloads\ClassExamples\Test_Data.xlsx'
workbook = openpyxl.load_workbook(file)
sheet = workbook.active
# for r in range(1, 6):
#     for c in range(1, 4):
#         sheet.cell(r,c).value='welcome'
# workbook.save(file)

# To write different data in all cells
sheet.cell(1,1).value = 'Names'
sheet.cell(1,2).value = 'Age'

sheet.cell(2,1).value = 'John'
sheet.cell(2,2).value = '43'

workbook.save(file)