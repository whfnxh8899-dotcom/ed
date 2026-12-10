# ? 1. 이름 입력받아 인사말 출력
name = input("이름을 입력해주세요: ")
print("안녕하세요 " + name + "님!")

# ? 2. 숫자 입력받아 계산하기
this_year = 2026
bitrh_year = int(input("태어난 해를 입력해주세요: "))
age = this_year - bitrh_year
print("당신의 나이:", age, "살")

# ? 3. 여러 개의 값 입력받기
nation = input("거주하는 나라를 입력해주세요: ")
city = input("거주하는 도시를 입력해주세요: ")
message = nation + "의 " + city + "에서 거주하시는군요!"
print(message)

# ? 4. 두 수 입력받아 사칙연산
number_1 = int(input("첫번째 숫자 입력: "))
number_2 = int(input("두번째 숫자 입력: "))
print(number_1**number_2)
print(number_1 % number_2)
print(number_1 + number_2)

# ? 5. 입력값 비교해 출력하기
temp = float(input("설비 온도를 입력해주세요: "))
is_over_80 = temp > 80
print("설비 온도 80 이상:", is_over_80)

# ? 6. 입력, 변환, 계산, 비교, 출력 (종합)
score_1 = int(input("첫번째 점수: "))
score_2 = int(input("두번째 점수: "))
score_3 = int(input("세번째 점수: "))
score_avg = (score_1 + score_2 + score_3) / 3
is_score_over_60 = score_avg >= 60
message = "이 반의 평균 점수는 60점 이상입니까?: " + str(is_score_over_60)
print(message)
