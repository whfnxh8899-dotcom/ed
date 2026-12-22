# 08_01 실습 3. os로 폴더 목록 살펴보기
#
# 1. os 모듈을 가져오세요.
# 2. getcwd로 현재 작업 폴더의 경로를 출력하세요.
# 3. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장하세요.
# 4. for문으로 모든 항목의 이름을 하나씩 출력하세요.
#    이어서 이름이 .csv로 끝나는 항목만 다시 출력하세요.
#
# 예상 결과
# 현재 작업 경로, data 폴더의 전체 목록, .csv 파일 목록 순으로 출력됩니다.
# (주의) data 폴더는 "현재 작업 폴더" 기준으로 찾음 → 작업 폴더 안에 data 폴더가 있어야 함


# * 01. os 모듈 가져오기
import os


# * 02. getcwd로 현재 작업 폴더의 경로 출력
print(os.getcwd())


# * 03. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장
items = os.listdir("data")


# * 04-1. for문으로 모든 항목의 이름을 하나씩 출력
print("--- 전체 목록 ---")
for name in items:
    print(name)


# * 04-2. 이름이 .csv로 끝나는 항목만 다시 출력  (endswith → 끝 글자 검사)
print("--- csv 파일 ---")
for name in items:
    if name.endswith(".csv"):
        print(name)


# 08_01 실습 4. os로 파일 존재 확인하기
#
# 1. os 모듈을 가져오세요.
# 2. os.path.join으로 폴더명 "data"와 파일명 "08_press.csv"를 연결하세요.
# 3. os.path.exists로 해당 경로가 존재하는지 확인하고 결과를 출력하세요.
# 4. if문으로 결과에 따라 "파일 있음" 또는 "파일 없음"을 출력하세요.
#
# 예상 결과
# 파일이 있으면 첫 줄에 True, 둘째 줄에 "파일 있음"이 출력됩니다.
# 파일이 없으면 첫 줄에 False, 둘째 줄에 "파일 없음"이 출력됩니다.


# * 01. os 모듈 가져오기
import os


# * 02. os.path.join으로 "data"와 "08_press.csv" 연결  (윈도우면 data\08_press.csv 가 됨)
path = os.path.join("data", "08_press.csv")


# * 03. os.path.exists로 경로가 있는지 확인하고 결과 출력  (True / False)
result = os.path.exists(path)
print(result)


# * 04. if문으로 결과에 따라 "파일 있음" / "파일 없음" 출력
if result:
    print("파일 있음")
else:
    print("파일 없음")


# 08_01 실습 5. datetime으로 점검 기록 남기기
#
# 1. os와 datetime 모듈을 가져오세요.
# 2. listdir로 data 폴더의 전체 항목 수를 구하세요.
# 3. datetime.datetime.now()로 현재 시각을 구해 변수에 저장하세요.
# 4. f-string으로 항목 수와 점검 시각을 한 줄에 출력하세요.
#
# 출력 형식
# 항목 N개, 점검 시각 YYYY-MM-DD HH:MM:SS.ffffff


# * 01. os와 datetime 모듈 가져오기
import os
import datetime


# * 02. listdir로 data 폴더 목록을 가져와 len으로 항목 수 구하기
count = len(os.listdir("data"))


# * 03. datetime.datetime.now()로 현재 시각 저장  (모듈 이름 datetime 안에 같은 이름의 datetime이 있음)
now = datetime.datetime.now()


# * 04. f-string으로 항목 수와 점검 시각을 한 줄에 출력
print(f"항목 {count}개, 점검 시각 {now}")
