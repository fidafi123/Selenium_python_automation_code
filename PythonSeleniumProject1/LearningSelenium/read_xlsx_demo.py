from openpyxl import Workbook, load_workbook
wb = load_workbook(filename='demoexcel.xlsx')
sh = wb.active

print(sh['A3'].value)
print(sh.cell(row = 2, column = 2).value)

row_count = sh.max_row
col_count = sh.max_column

for i in range(1, row_count +1):
    for j in range(1, col_count + 1):
        print(sh.cell(row=i, column = j).value, end = ' ')
    print('\n')