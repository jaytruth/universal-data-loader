import csv

print(csv.list_dialects())
field_names = ['id','name','department','salary']
with open("employees.csv",mode = 'r',encoding='utf-8',newline = "") as file:
    reader = csv.reader(file,delimiter=",",quotechar="'",skipinitialspace=True,doublequote=True,escapechar="\\")
    for row in reader:
        print(row[2])
        
with open("employees.csv",mode = 'r',encoding='utf-8',newline = "") as file:
    reader = csv.DictReader(file,fieldnames=field_names)
    for row in reader:
        print(row)
# with open("employees.csv",mode = 'r',encoding='utf-8',newline = "") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         id = row["id"]
#         print(id)
#         name = row["name"]
#         print(name)
#         department = row["department"]
#         print(department)
#         salary = row["salary"]
#         print(salary)
with open("employees.csv",mode = 'r',encoding='utf-8',newline = "") as file:
    reader = csv.DictReader(file,fieldnames=field_names,restkey="extra_columns",restval='UNKNOWN')
    for row in reader:
        print(row)



#                                     Writing csv

with open("samples.csv",mode = 'w',encoding = 'utf-8',newline="") as file:
    writer = csv.writer(file,quoting =csv.QUOTE_NONNUMERIC)
    rows = [
        ["1","Alice","Engineering","85000","she said,Hello"],
        ["2","Bob","Finance","76000"],
        ["3","Jake","Health","46000"]
    ]
    writer.writerow([
        "id",
        "name",
        "department",
        "salary"
    ])
    writer.writerows(rows)



with open("samples.csv",mode = 'a',encoding = 'utf-8',newline = "") as file:
    writer = csv.writer(file)
    writer.writerow([5,'Trie','Data Structures',4560000])

    

with open("sample.csv",mode = 'w',newline = "",encoding = 'utf-8') as file:
    writer = csv.DictWriter(file,fieldnames=['id','name','salary'])
    writer.writeheader()
    writer.writerow({
        "id" : "1",
        "name" : "Alice",
        "salary" : 100000
    })
    writer.writerow({
        "id" : "2",
        "name" : "Bob",
        "salary" : "500000"
    })
