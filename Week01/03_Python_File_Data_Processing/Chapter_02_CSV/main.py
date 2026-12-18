import csv

department_count  = {}
with open("employees.csv", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        department = row['department']
    #     if department in department_count:
    #         department_count[department]+=1
    #     else:
    #         department_count[department] = 1
        department_count[department] = department_count.get(department,0)+1 

print(department_count)