print('----------------------------------')
print('txt readlines')
with open('data.txt', encoding="utf-8") as f:
    test = f.readlines()
    print(test)

print('----------------------------------')
print('txt line strip')
with open('data.txt', encoding="utf-8") as f:
    for line in f:
        print(line.strip())

print('----------------------------------')
print('csv')
import csv
with open('data.csv', encoding="utf-8", newline='') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

print('----------------------------------')
print('json')
import json
with open('data.json', encoding="utf-8") as f:
    data = json.load(f)
    print(data)