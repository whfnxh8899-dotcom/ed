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
# 파일명: 09_ict_inspection_22_261222_5.csv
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


# ! ==================================================================
# 09_02 실습 3. 합계에서 빠진 검사 기록 확인하기
#
# 검사 기록 21건 중 몇 건이 합계에 들어갔고 나머지는 왜 빠졌는지 보고합니다.
#
# 1. 실습 2의 파일 읽기 부분을 그대로 두고 09_ict_inspection_dirty.csv를 사용하세요.
# 2. 숫자로 바꿀 수 있는 측정값은 음수도 합산하고, 실습 5를 위해 목록에 담으세요.
# 3. 제외 사유를 빈칸, 문자, 측정값 칸 자체가 없는 경우로 구분해 건수를 세세요.
# 4. 전체, 집계, 제외 건수와 합계(소수 둘째 자리), 사유별 제외 건수를 출력하세요.
# 5. 검사ID 9003의 -999는 합계에 들어갈까요? 그 이유를 설명하세요.
#
# 실행 결과
# 전체 21건, 집계 17건, 제외 4건, 합계 27594.74
# {'빈칸': 3, '문자': 1, '칸 없음': 0}

import os
import csv

name = "09_ict_inspection_dirty.csv"
path = os.path.join("data", name)

rows = []
values = []
total = 0
reasons = {"빈칸": 0, "문자": 0, "칸 없음": 0}

try:
    with open(path, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
except FileNotFoundError:
    print("파일 없음")

for row in rows[1:]:
    try:
        text = row[2]
    except IndexError:
        reasons["칸 없음"] += 1
        continue

    if text == "":
        reasons["빈칸"] += 1
        continue

    try:
        value = float(text)
    except ValueError:
        reasons["문자"] += 1
        continue

    values.append(value)
    total = total + value

all_count = len(rows[1:])
used_count = len(values)
skip_count = all_count - used_count

print(f"전체 {all_count}건, 집계 {used_count}건, 제외 {skip_count}건, 합계 {total:.2f}")
print(reasons)


# * 01. 실습 2의 파일 읽기 부분은 그대로, 파일명만 dirty 파일로 고정
#   os.path.join("data", name) + with open + except FileNotFoundError 는 실습 2와 같음
#   rows = [] 로 먼저 만들어 두어서, 파일이 없어도 아래 반복문이 0건으로 그냥 지나감


# * 02. 숫자로 바뀌는 측정값은 values 목록에 담고 total에 더하기 (음수 포함)
#   values.append(value) → append(덧붙이다) → 리스트 끝에 값을 하나 추가 → 실습 5에서 다시 씀


# * 03. 제외 사유를 세 가지로 나눠 세기
#   사유마다 대처(세는 칸)가 다르므로 실습 2처럼 묶지 않고 하나씩 나눔 (PDF 12쪽: 대처가 다르면 나누기)
#   row[2] 접근에서 IndexError        → "칸 없음"  (예: 9004,A2,128.5 는 측정값 칸은 있어서 여기 해당 안 됨)
#   text == ""  (빈 문자열)           → "빈칸"     (-2, -1, 9002 → 3건)
#   float(text)에서 ValueError        → "문자"     (9001 "결측" → 1건)
#   reasons["빈칸"] += 1 → 딕셔너리에서 "빈칸" 칸의 값을 1 늘림 ( += 1 은 = 값 + 1 과 같음)
#   ※ 빈칸도 float("")에서 ValueError가 나지만, 문자와 구분하려고 float 전에 if로 먼저 걸러 냄


# * 04. 전체·집계·제외 건수, 합계, 사유별 건수 출력
#   len(rows[1:]) → 헤더를 뺀 전체 행 수 21
#   len(values)   → 숫자로 바뀐 행 수 17
#   21 - 17 = 4   → 제외 건수
#
#   [실행 결과]
#   전체 21건, 집계 17건, 제외 4건, 합계 27594.74
#   {'빈칸': 3, '문자': 1, '칸 없음': 0}


# * 05. 검사ID 9003의 -999는 합계에 들어갈까?
#   → 들어간다.
#   float("-999")는 -999.0으로 문제없이 바뀌는 "정상 숫자"라서 파이썬은 아무 예외도 내지 않는다.
#   우리는 -999를 "측정 실패 표시"로 알지만 파이썬은 모르므로,
#   빼려면 0~5000 같은 범위를 직접 검사해야 한다 → 실습 5에서 raise로 처리


# ! ==================================================================
# 09_02 실습 4. 검사 파일 하나가 빠져도 계속 읽기
#
# 검사 파일 세 개 중 두 번째 파일이 빠져도 마지막 파일까지 읽어야 합니다.
#
# 1. data 폴더에서 아래 파일 세 개를 순서대로 끝까지 읽으세요.
# 2. 첫 파일은 09_ict_inspection.csv, 두 번째는 09_없는파일.csv입니다.
# 3. 세 번째는 09_ict_inspection_dirty.csv입니다. 없는 파일은 만들지 마세요.
# 4. 파일이 없으면 해당 파일명을 알리고 다음 파일을 계속 읽으세요.
# 5. 끝까지 읽은 파일 수를 출력하고 세 번째 파일까지 처리했는지 확인하세요.
#
# 실행 결과
# 파일 없음: 09_없는파일.csv
# 읽은 파일: 2개

import os

names = ["09_ict_inspection.csv", "09_없는파일.csv", "09_ict_inspection_dirty.csv"]
read_count = 0

for name in names:
    path = os.path.join("data", name)
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("파일 없음:", name)
        continue
    else:
        read_count += 1

print(f"읽은 파일: {read_count}개")


# * 01~03. 세 파일명을 리스트에 순서대로 담고 for로 하나씩 읽기
#   names 리스트 순서 = 읽는 순서 (첫 번째 → 없는 파일 → dirty)
#   f.readlines() → read lines(여러 줄 읽기) → 파일 끝까지 모든 줄을 리스트로 돌려줌 = "끝까지 읽기"
#   없는 파일은 만들지 않음 → open이 실패하게 그냥 둠


# * 04. 파일이 없으면 파일명을 알리고 continue로 다음 파일로
#   try를 반복문 "안"에 두었으므로 두 번째 파일에서 오류가 나도 세 번째 파일까지 계속 감
#   (try를 for 바깥에 두면 두 번째 파일에서 반복 전체가 멈춰 세 번째는 못 읽음)


# * 05. 끝까지 읽은 파일 수 출력
#   else → try가 오류 없이 끝났을 때만 실행 (PDF 5~7쪽) → 성공한 파일만 read_count + 1
#   읽은 파일: 2개 → 1번째와 3번째 파일 = 세 번째 파일까지 처리됨
#
#   [실행 결과]
#   파일 없음: 09_없는파일.csv
#   읽은 파일: 2개


# ! ==================================================================
# 09_02 실습 5. 측정 실패 표시가 평균에 미치는 영향
#
# 측정 실패를 뜻하는 -999가 평균을 얼마나 바꾸는지 확인합니다.
#
# 1. 값과 하한, 상한을 받아 범위 안의 값은 실수로 반환하는 함수를 만드세요.
# 2. 변환 실패와 범위 위반은 ValueError로 알리세요. 범위 위반에는 raise를 쓰세요.
# 3. 하한 0, 상한 5000으로 '0', '5000', '결측', '-999', '5001'의 통과 여부를 출력하세요.
# 4. 0 이상 5000 이하를 기준으로 실습 3의 측정값을 검증해 실패한 값만 빼세요.
# 5. 검증 전후의 건수와 평균을 출력하세요. 평균은 소수 둘째 자리까지 표시하세요.
#
# 마지막 두 줄
# 검증 전 17건, 평균 1623.22
# 검증 후 16건, 평균 1787.11


def check_value(text, low, high):
    value = float(text)
    if not (low <= value <= high):
        raise ValueError("정상 범위 밖")
    return value


tests = ["0", "5000", "결측", "-999", "5001"]

for text in tests:
    try:
        check_value(text, 0, 5000)
    except ValueError as e:
        print(f"{text}: 실패 ({e})")
    else:
        print(f"{text}: 통과")

valid = []

for value in values:
    try:
        valid.append(check_value(value, 0, 5000))
    except ValueError:
        continue

print(f"검증 전 {len(values)}건, 평균 {sum(values) / len(values):.2f}")
print(f"검증 후 {len(valid)}건, 평균 {sum(valid) / len(valid):.2f}")


# * 01. 값·하한·상한을 받아 범위 안이면 실수로 돌려주는 함수
#   def check_value(text, low, high) → 검증만 하는 함수 (대응은 호출하는 쪽 try-except가 함, PDF 19쪽)
#   return value → 통과한 값을 실수로 돌려줌


# * 02. 변환 실패와 범위 위반 모두 ValueError로 알리기
#   변환 실패 : float("결측") → 파이썬이 스스로 ValueError를 냄
#   범위 위반 : -999, 5001은 숫자라서 파이썬은 오류를 안 냄
#              → if not (low <= value <= high): 범위 "안이 아니면"
#              → raise ValueError("정상 범위 밖")  (raise = 일으키다 → 우리가 직접 예외를 발생시킴)
#   두 경우 모두 ValueError라서 except ValueError 하나로 받을 수 있음


# * 03. '0', '5000', '결측', '-999', '5001' 통과 여부 출력
#   except ValueError as e → e에 예외 원인 메시지가 담김 (PDF 16쪽)
#   else → 예외가 없을 때만 "통과" 출력
#
#   [실행 결과]
#   0: 통과
#   5000: 통과                       (이하 = 같아도 통과)
#   결측: 실패 (could not convert string to float: '결측')   ← 파이썬이 만든 메시지
#   -999: 실패 (정상 범위 밖)                                  ← raise로 우리가 만든 메시지
#   5001: 실패 (정상 범위 밖)


# * 04. 실습 3의 values(17개)를 0~5000으로 검증해 실패한 값만 빼기
#   values는 실습 3에서 만든 목록 → 실습 3을 먼저 실행해야 있음
#   check_value(value, 0, 5000) → 이미 실수지만 float(실수)도 그대로 실수라 문제없음
#   통과 → valid에 append / 실패(-999 한 건) → continue로 건너뜀


# * 05. 검증 전후 건수와 평균 출력
#   sum(리스트) → 합계, len(리스트) → 개수, 평균 = 합계 / 개수
#
#   [마지막 두 줄]
#   검증 전 17건, 평균 1623.22
#   검증 후 16건, 평균 1787.11     → -999 한 건을 빼니 평균이 163.89 올라감 (PDF 25쪽)
