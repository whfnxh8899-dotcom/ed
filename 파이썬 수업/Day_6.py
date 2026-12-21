# print("hello")
# # 01 리스트 준비
# date_list = ("2025", "01", "15")

# # 02 '-'으로 연결하여 합치기
# result = "-".join(date_list)

# print(result)  # 2025-01-15
# text = "정 상 가 동"
# text = text.replace(" ", "")  # 공백 제거
# print(text)  # 정상가동
# phone = "010-1234-5678".replace("-", "")
# print(phone)  # 01012345678
# text = "설비 정상 가동"
# text = text.replace("정상", "점검")
# print(text)  # 설비 점검 가동
# text = "2025.1.15"
# print(2025, 1, 15, sep="-")
# print(2025, 1, 15, sep=", ")
# text = "2025/01/15"
# print(text.replace("/", "-"))
# text = "1, NOMARL ,25.3"
# print(text.split(","))
# spilt_text = text.split(",")
# print(spilt_text[1].strip().lower())
# A = "설비"
# B = "온도"
# print(f"{A pump_A, B 87도}")
# # 01 설비명·온도를 변수로 저장
name = "PUMP_A"
temp = 87

# 02 f-string으로 출력
print(f"설비 {name}, 온도 {temp}도,가위")

a, b, c = 80, 91, 90
print(f"평균 {(a+b+c)/3}")
