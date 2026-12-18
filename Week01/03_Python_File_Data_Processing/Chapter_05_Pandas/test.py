import csv

with open("employees.csv", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    next(reader, None)  # 첫 줄의 컬럼명 건너뛰기

    result = {"name": [], "department": [], "score": []}
    for row in reader:
        result["name"].append(row[0])
        result["department"].append(row[1])
        result["score"].append(int(row[2]))

print(result)
print(f"전체 직원 수: {len(result['name'])}")
print(f"평균 점수: {sum(result['score']) / len(result['score'])}")
print(f"최고 점수: {max(result['score'])}")
print(f"최저 점수: {min(result['score'])}")
print(f"80점 이상 직원 수: {len(list(x for x in result['score'] if x >= 80))}")

departments = set(result["department"])
for department in departments:
    print(
        f"{department} 직원 수: {len([x for x in result['department'] if x == department])}"
    )

goodEmployee = [
    {"name": name, "department": department, "score": score}
    for name, department, score in zip(
        result["name"], result["department"], result["score"]
    )
    if score >= 80
]
with open("employees.csv", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "department", "score"])
    writer.writerows(goodEmployee)