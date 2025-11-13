# (ChatGPT 물어 본 결과)
import csv

# 읽기 및 수정
rows = []
with open("test.csv", newline='') as fd:
    reader = csv.DictReader(fd)
    for row in reader:
        if row['id'] == '2':
            row['pass'] = 'pass1.'  # 비밀번호 수정
        rows.append(row)

# 쓰기
with open("test2.csv", "w", newline='') as fd:
    fieldnames = ['id', 'name', 'pass']  # CSV 컬럼 순서 지정
    writer = csv.DictWriter(fd, fieldnames=fieldnames)
    writer.writeheader()  # 헤더 쓰기
    writer.writerows(rows)

print("[  OK  ] 변경된 CSV 파일이 저장되었습니다.")