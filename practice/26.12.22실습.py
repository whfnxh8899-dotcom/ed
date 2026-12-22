# # 08_01 실습 3. os로 폴더 목록 살펴보기
# #
# # 1. os 모듈을 가져오세요.
# # 2. getcwd로 현재 작업 폴더의 경로를 출력하세요.
# # 3. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장하세요.
# # 4. for문으로 모든 항목의 이름을 하나씩 출력하세요.
# #    이어서 이름이 .csv로 끝나는 항목만 다시 출력하세요.
# #
# # 예상 결과
# # 현재 작업 경로, data 폴더의 전체 목록, .csv 파일 목록 순으로 출력됩니다.
# # (주의) data 폴더는 "현재 작업 폴더" 기준으로 찾음 → 작업 폴더(ed) 안에 data 폴더가 있어야 함  (PDF 29쪽)


# # * 01. os 모듈 가져오기  (PDF 30쪽)
# #   os = Operating System(운영체제) → 컴퓨터의 폴더·파일을 다루는 도구 상자
# import os


# # * 02. getcwd로 현재 작업 폴더의 경로 출력  (PDF 30~31쪽)
# #   getcwd = get current working directory → "지금 서 있는 폴더"의 절대경로를 문자열로 돌려줌
# #   괄호 안은 비워 둠 (현재 위치를 묻는 것이라 넣을 값이 없음)
# print(os.getcwd())


# # * 03. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장  (PDF 32~33쪽)
# #   listdir = list directory → 폴더 안의 파일·폴더 이름을 리스트로 돌려줌
# items = os.listdir("data")


# # * 04-1. for문으로 모든 항목의 이름을 하나씩 출력  (PDF 33쪽)
# print("--- 전체 목록 ---")
# for name in items:
#     print(name)


# # * 04-2. 이름이 .csv로 끝나는 항목만 다시 출력  (PDF 33쪽 — csv만 고르려면 조건문)
# #   endswith = ends with(~로 끝나다) → 글자가 ".csv"로 끝나면 True, 아니면 False
# print("--- csv 파일 ---")
# for name in items:
#     if name.endswith(".csv"):
#         print(name)


# # 08_01 실습 4. os로 파일 존재 확인하기
# #
# # 1. os 모듈을 가져오세요.
# # 2. os.path.join으로 폴더명 "data"와 파일명 "08_press.csv"를 연결하세요.
# # 3. os.path.exists로 해당 경로가 존재하는지 확인하고 결과를 출력하세요.
# # 4. if문으로 결과에 따라 "파일 있음" 또는 "파일 없음"을 출력하세요.
# #
# # 예상 결과
# # 파일이 있으면 첫 줄에 True, 둘째 줄에 "파일 있음"이 출력됩니다.
# # 파일이 없으면 첫 줄에 False, 둘째 줄에 "파일 없음"이 출력됩니다.


# # * 01. os 모듈 가져오기  (실습 3에서 이미 가져왔지만, 문제를 따로 볼 수 있게 한 번 더 적음)
# import os


# # * 02. os.path.join으로 "data"와 파일명 연결  (PDF 35~36쪽)
# #   join = 잇다 → 폴더명과 파일명을 운영체제에 맞는 구분자로 이어 경로를 만듦
# #   윈도우 → data\08_press_20_261221_3.csv / 맥·리눅스 → data/08_press_20_261221_3.csv
# #   ※ 실제 파일 이름이 08_press_20_261221_3.csv 라서 그 이름으로 연결함
# path = os.path.join("data", "08_press_20_261221_3.csv")


# # * 03. os.path.exists로 경로가 있는지 확인하고 결과 출력  (PDF 35쪽)
# #   exists = 존재하다 → 그 경로에 파일이나 폴더가 있으면 True, 없으면 False
# result = os.path.exists(path)
# print(result)


# # * 04. if문으로 결과에 따라 "파일 있음" / "파일 없음" 출력  (PDF 34쪽 — 읽기 전에 먼저 확인)
# if result:
#     print("파일 있음")
# else:
#     print("파일 없음")


# # 08_01 실습 6. 폴더에서 csv 파일만 골라내기
# #
# # 1. os 모듈을 가져오고 listdir로 data 폴더의 목록을 구하세요.
# # 2. 빈 리스트를 만들고 for문과 if문으로 .csv로 끝나는 이름만 모으세요.
# # 3. 모은 파일마다 os.path.join으로 폴더명과 파일명을 연결하세요.
# # 4. 첫 줄에 [CSV]를 출력하고, 다음 줄부터 각 경로 앞에 -를 붙여 출력하세요.
# #
# # 출력 예시
# # [CSV]
# #  - data/08_press.csv
# #  - data/09_ict_inspection.csv
# # (윈도우에서는 join이 역슬래시를 넣어서 data\08_press.csv 처럼 나옴)


# # * 01. os 모듈을 가져오고 listdir로 data 폴더의 목록 구하기  (PDF 32~33쪽, 40쪽)
# #   listdir = list directory → 폴더 안의 파일·폴더 이름을 리스트로 돌려줌
# import os

# items = os.listdir("data")


# # * 02. 빈 리스트를 만들고 for-if로 .csv로 끝나는 이름만 모으기  (PDF 33쪽, 40쪽)
# #   endswith = ends with(~로 끝나다) → ".csv"로 끝나면 True
# #   append = 덧붙이다 → 리스트 맨 뒤에 값을 하나 추가
# csv_files = []
# for name in items:
#     if name.endswith(".csv"):
#         csv_files.append(name)


# # * 03·04. 모은 파일마다 path.join으로 경로를 만들고, [CSV] 아래에 - 를 붙여 출력  (PDF 35~36쪽)
# #   join = 잇다 → 폴더명과 파일명을 운영체제에 맞는 구분자로 이어 경로를 만듦
# print("[CSV]")
# for name in csv_files:
#     path = os.path.join("data", name)
#     print(" -", path)


# 08_02 실습 1. open으로 파일 읽기
#
# 1. open으로 data/08_press.csv를 읽기 모드("r"), utf-8로 여세요.
# 2. read로 파일 전체를 읽어 출력한 뒤 close로 파일을 닫으세요.
# 3. 같은 파일을 다시 열어 readlines로 읽고 결과를 출력하세요.
# 4. 두 결과의 차이를 비교하고 close로 파일을 닫으세요.
#
# 예상 결과
# read는 파일 전체를 하나의 문자열로 반환합니다.
# readlines는 각 줄을 문자열로 담은 리스트를 반환합니다.
#
# ※ 실제 파일 이름은 data/08_press_20_261221_3.csv 라서 그 이름으로 엽니다.


# # * 01. open으로 파일을 읽기 모드 r, utf-8로 열기  (PDF 6~8쪽)
# #   open = 열다 → 파일과 연결된 통로(파일 객체)를 돌려줌
# #   "r" = read(읽기) 모드 / encoding="utf-8" → 한글이 깨지지 않게 읽는 약속
# f = open("data/08_press_20_261221_3.csv", "r", encoding="utf-8")


# # * 02. read로 전체를 한 문자열로 읽어 출력하고 close로 닫기  (PDF 10쪽, 12쪽)
# #   read = 읽다 → 파일 전체를 하나의 문자열로 돌려줌
# #   close = 닫다 → 파일 연결을 끊음(열었으면 꼭 닫기)
# text = f.read()
# f.close()

# print("[read 결과]")
# print(text)


# # * 03. 다시 열어 readlines로 줄 리스트를 읽어 출력하기  (PDF 10~11쪽)
# #   readlines = read lines(줄들을 읽다) → 각 줄을 문자열로 담은 리스트를 돌려줌
# f = open("data/08_press_20_261221_3.csv", "r", encoding="utf-8")
# lines = f.readlines()


# # * 04. 두 결과의 차이를 비교하고 close로 닫기  (PDF 10쪽, 15쪽)
# #   type(값).__name__ → 값의 자료형 이름(str, list 등)
# #   len = length(길이) → 문자열이면 글자 수, 리스트면 항목 수
# f.close()

# print("[readlines 결과]")
# print(lines)

# print("[비교]")
# print("read      :", type(text).__name__, len(text))  # str → 글자 수
# print("readlines :", type(lines).__name__, len(lines))  # list → 줄 수 13


# 08_02 실습 2. with open으로 파일에 쓰기
#
# 1. with open으로 08_out.txt를 쓰기 모드("w"), utf-8로 여세요.
# 2. write로 "프레스 점검 시작"과 "이상 없음"을 차례로 쓰세요.
#    각 문장 끝에는 줄바꿈 기호(\n)를 넣으세요.
# 3. with 블록을 끝내 파일이 자동으로 닫히도록 하세요.
# 4. 파일을 읽기 모드("r")로 다시 열어 저장한 내용을 출력하세요.
#
# 예상 결과
# 프레스 점검 시작
# 이상 없음


# # * 01. with open으로 08_out.txt를 쓰기 모드 w, utf-8로 열기  (PDF 9쪽, 13쪽)
# #   with = ~와 함께 → 블록 안에서만 파일을 쓰고, 블록이 끝나면 자동으로 닫아 줌
# #   "w" = write(쓰기) 모드 → 파일이 없으면 새로 만들고, 있으면 내용을 지우고 새로 씀
# with open("08_out.txt", "w", encoding="utf-8") as f:

#     # * 02. write로 두 문장을 차례로 쓰기 (문장 끝마다 \n)  (PDF 16쪽)
#     #   write = 쓰다 → 문자열을 파일에 그대로 씀 (줄바꿈은 자동으로 안 붙어서 \n을 직접 넣음)
#     f.write("프레스 점검 시작\n")
#     f.write("이상 없음\n")

# # * 03. with 블록이 끝났으므로 파일이 자동으로 닫힘 → close() 필요 없음  (PDF 12~13쪽)


# # * 04. 읽기 모드 r로 다시 열어 저장한 내용 출력하기  (PDF 10쪽, 14쪽)
# #   read = 읽다 → 파일 전체를 하나의 문자열로 돌려줌
# #   end="" → print가 끝에 줄바꿈을 한 번 더 붙이지 않게 함 (파일에 이미 \n이 있음)
# with open("08_out.txt", "r", encoding="utf-8") as f:
#     print(f.read(), end="")


# 08_02 실습 3. a 모드로 기록 이어붙이기
#
# 1. with open으로 08_log.txt를 추가 모드("a"), utf-8로 여세요.
# 2. write로 "추가 기록"을 쓰고 줄바꿈 기호(\n)를 넣으세요.
# 3. 읽기 모드("r")로 다시 열어 파일 전체를 출력하세요.
# 4. 코드를 한 번 더 실행해 기존 내용이 남아 있는지 확인하세요.
#    쓰기 모드("w")와 어떤 차이가 있는지 비교하세요.
#
# 예상 결과
# 실행할 때마다 기존 내용 뒤에 "추가 기록"이 한 줄씩 쌓입니다.


# * 01. with open으로 08_log.txt를 추가 모드 a, utf-8로 열기  (PDF 9쪽, 17쪽)
#   "a" = append(덧붙이다) 모드 → 기존 내용은 그대로 두고 맨 뒤에 이어서 씀
#                                  (파일이 없으면 새로 만듦)
with open("08_log.txt", "a", encoding="utf-8") as f:

    # * 02. write로 "추가 기록"과 줄바꿈 기호 쓰기  (PDF 17쪽)
    #   write = 쓰다 → 문자열을 파일에 씀 (\n을 넣어야 다음 기록이 새 줄에서 시작)
    f.write("추가 기록\n")


# * 03. 읽기 모드 r로 다시 열어 파일 전체 출력하기  (PDF 10쪽, 17쪽)
#   read = 읽다 → 파일 전체를 하나의 문자열로 돌려줌
print("[08_log.txt 전체 내용]")
with open("08_log.txt", "r", encoding="utf-8") as f:
    print(f.read(), end="")


# * 04. 한 번 더 실행해서 w 모드와 비교하기  (PDF 9쪽)
#   a 모드 → 실행할 때마다 "추가 기록"이 한 줄씩 늘어남 (1번 실행: 1줄, 2번: 2줄, 3번: 3줄 ...)
#   w 모드 → 열 때마다 기존 내용을 지우므로 몇 번 실행해도 항상 1줄만 남음
#   (실습 2의 08_out.txt가 몇 번 실행해도 두 줄뿐인 이유가 바로 w 모드라서)
