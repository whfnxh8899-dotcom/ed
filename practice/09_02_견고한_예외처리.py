# ! ==================================================================
# 09_02 실습 1. 오류가 나도 파일이 닫힐까?
#
# 검사 파일의 첫 줄을 읽다가 오류가 나면 파일이 닫히는지 확인합니다.
# 이 실습은 별도 파일에서 실행하세요.
#
# 1. data/09_ict_inspection.csv를 UTF-8로 열고 파일 객체를 f에 저장하세요.
# 2. 정수 하나를 입력받아 첫 줄에서 해당 인덱스의 글자를 출력하세요.
# 3. finally에서 파일을 닫고 f.closed를 출력해 닫혔는지 확인하세요.
# 4. 인덱스 0과 999를 각각 입력해 두 번 실행하세요.
# 5. IndexError는 처리하지 말고, 두 실행에서 파일이 닫혔는지 비교하세요.
#
# 확인할 결과
# 0을 입력하면 첫 글자 "검"과 "파일 닫힘: True"가 나옵니다.
# 999를 입력하면 "파일 닫힘: True"와 IndexError가 모두 보입니다.

# f = open("data/09_ict_inspection_22_261222_5.csv", "r", encoding="utf-8")

# try:
#     index = int(input("인덱스: "))
#     first_line = f.readline()
#     print(first_line[index])
# finally:
#     f.close()
#     print("파일 닫힘:", f.closed)


# * 01. 검사 파일을 UTF-8로 열고 f에 저장
#   open(파일명, "r", encoding="utf-8") → 읽기(r) 모드로 열어 파일 객체를 돌려줌
#   문제에는 data/09_ict_inspection.csv라고 되어 있지만, 실제 검사 데이터(첫 줄이 "검사ID,...")는
#   data/09_ict_inspection_22_261222_5.csv 이므로 그 이름을 씀
#   (data/09_ict_inspection.csv는 첫 줄이 "보드ID,..."인 다른 파일이라 첫 글자가 "보"로 나옴)
#   ※ VS Code에서 ed 폴더 기준으로 실행해야 data/ 경로를 찾음


# * 02. 정수를 입력받아 첫 줄의 해당 인덱스 글자 출력
#   int(input("인덱스: ")) → 입력한 문자열 "0"을 정수 0으로 바꿈
#   f.readline()           → read line(한 줄 읽기) → 첫 줄 "검사ID,부품명,..." 을 문자열로 돌려줌
#   first_line[0]          → 0번째 글자 "검"
#   first_line[999]        → 첫 줄은 999글자보다 짧음 → IndexError (인덱스 범위 밖)


# * 03. finally에서 파일을 닫고 f.closed 출력
#   finally = 마지막으로 → try 안에서 오류가 나든 안 나든 "반드시" 실행되는 칸
#   f.close()  → 파일 닫기
#   f.closed   → 닫혔으면 True, 열려 있으면 False (괄호 없는 속성)


# * 04~05. 0과 999로 두 번 실행해 비교 (IndexError는 except로 처리하지 않음)
#   [0 입력]
#   인덱스: 0
#   검
#   파일 닫힘: True
#
#   [999 입력]
#   인덱스: 999
#   파일 닫힘: True                 ← 프로그램이 멈추기 "전에" finally가 먼저 실행됨
#   Traceback (most recent call last):
#     File "...09_02_견고한_예외처리.py", line 22, in <module>
#       print(first_line[index])
#   IndexError: string index out of range
#
#   → except가 없어서 IndexError로 프로그램은 멈추지만, 그 전에 finally가 실행되어
#     두 경우 모두 파일은 닫힌다 (파일 닫힘: True)


# ! ==================================================================
# 09_02 실습 2. 검사 파일의 측정값 합계 구하기
#
# 파일이 없거나 일부 측정값을 읽을 수 없는 날에도 합계를 표시합니다.
#
# 1. 파일명만 입력받아 data 폴더에서 해당 CSV를 읽으세요.
# 2. 첫 줄은 헤더입니다. 둘째 줄부터 세 번째 칸인 측정값을 합산하세요.
# 3. 측정값 칸이 없거나 실수로 바꿀 수 없으면 그 행만 빼세요. 음수는 포함하세요.
# 4. 파일이 없으면 "파일 없음"을 출력하고 합계는 0.00으로 표시하세요.
# 5. 아래 두 파일명으로 각각 실행하고 합계를 소수 둘째 자리까지 출력하세요.
#
# 실행 예시 2회
# 파일명: 09_ict_inspection_dirty.csv
# 합계: 27594.74
#
# 파일명: 09_없는파일.csv
# 파일 없음
# 합계: 0.00

import os
import csv

name = input("파일명: ")
path = os.path.join("data", name)

total = 0

try:
    with open(path, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    for row in rows[1:]:
        try:
            total = total + float(row[2])
        except (IndexError, ValueError):
            continue
except FileNotFoundError:
    print("파일 없음")

print(f"합계: {total:.2f}")


# * 01. 파일명만 입력받아 data 폴더 경로 만들기
#   os.path.join("data", name) → join(잇다) → "data" 폴더와 파일명을 경로로 이어 줌
#   예) "09_없는파일.csv" → "data\09_없는파일.csv"   (08_01에서 배운 함수)


# * 02. with open으로 읽고, 헤더를 뺀 둘째 줄부터 세 번째 칸(row[2]) 더하기
#   with open(...) as f   → 블록이 끝나면 파일을 자동으로 닫아 줌 (실습 1의 finally + close 역할)
#   csv.reader(f)         → 한 줄을 쉼표로 나눠 리스트로 만들어 줌  ["2197", "E2", "0.0", ...]
#   list(...)             → 모든 행을 리스트 하나에 담음
#   rows[1:]              → 0번째(헤더)를 빼고 1번째 행부터 끝까지
#   float(row[2])         → 세 번째 칸(인덱스 2) 측정값을 실수로 바꿈 → 음수도 그대로 더해짐


# * 03. 측정값 칸이 없거나 실수로 못 바꾸면 그 행만 건너뛰기
#   반복문 "안"에 try를 넣어야, 한 행이 실패해도 나머지 행은 계속 더함
#   row[2]가 없음 (칸 부족)     → IndexError
#   float("") 빈칸, float("abc") → ValueError
#   except (IndexError, ValueError) → 괄호로 묶으면 두 예외를 한 번에 처리
#   continue → 계속하다 → 이번 행은 버리고 다음 행으로 넘어감


# * 04. 파일이 없으면 "파일 없음", 합계는 0.00
#   바깥 try에서 open이 실패하면 FileNotFoundError → "파일 없음" 출력
#   total은 처음에 0으로 만들어 두었으므로 그대로 0 → 합계: 0.00


# * 05. 합계를 소수 둘째 자리까지 출력
#   f"합계: {total:.2f}" → .2f = 소수점 아래 2자리(f = float)로 표시
#
#   [실행 결과]
#   파일명: 09_ict_inspection_dirty.csv        → 합계: 27594.74   (문제 예시 값, data 폴더에 이 파일이 있어야 나옴)
#   파일명: 09_없는파일.csv                    → 파일 없음 / 합계: 0.00
#   파일명: 09_ict_inspection_22_261222_5.csv  → 합계: 28465.24   (빈칸인 마지막 두 행 -2, -1은 ValueError로 빠짐)
