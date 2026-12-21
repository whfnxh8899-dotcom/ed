# *실습 1번

# N = int(input("끝 숫자 N: "))

# ! N번까지만 추출되기 때문에 +1을 해준다
# for i in range(1, N + 1):
#     print(i)
# print()


# for i in range(2, N + 1, 2):
#     print(i)
# print()


# for i in range(N, 0, -1):
#     print(i)
# print()

# *실습 2번

# N = int(input("N: "))
# total = 0

# for i in range(1, N + 1):
#     total += i

# print("합:", total)  # N=10이면 55

# * 실습 3번

# for dan in range(2, 10):
#     for su in range(1, 10):
#         print(dan, "×", su, "=", dan * su)
#     print("----------")

# # * 실습 4번

# n = int(input("측정 횟수: "))
# count = 0

# for i in range(n):
#     value = float(input("측정값: "))
#     if value > 80:
#         count += 1

# print("초과 개수:", count)

# * 실습 1번

# answer = 7  # 목표값
# guess = 0  # 시작 상태 (정답과 다른 값)

# while guess != answer:
#     guess = int(input("맞혀 보세요: "))

# print("정답입니다!")


# * 실습 2번
# found = False  # 아직 못 찾음
# n = int(input("횟수: "))

# for i in range(n):
#     v = int(input("측정값: "))
#     if v > 80:
#         found = True  # 찾았다고 표시
#         break  # 반복 종료

# if found:
#     print("발견")
# else:
#     print("없음")
# found = False
# n = int(input("횟수 입력: "))
# for i in range(n):
#     v = int(input("측정값: "))
#     if v > 80:
#         found = True
#         break

#     if found:
#         print("발견")
#     else:
#         print("없음")

# temps = [25, 32, 28, 35, 27]  # 템프에 리스트를 만들어줌
# for t in temps:  # 리스트의 값을 앞에서부터 하나씩 t에 넣으면서 반복
#     if t > 30:  # t가30 보다 크다면 아래 프린트가 출력됨
#         print(t, "도", "*고온 주의*".strip())
# # 32 고온 주의 / 35 고온 주의

# temps = [25, 32, 28, 35, 19]  # 템프에 리스트를 만들어줌
# for t in temps:  # 리스트의 값을 앞에서부터 하나씩 t에 넣으면서 반복
#     if t >= 30:  # t가 30이상일경우 아래 프린트 출력
#         print(t, "고온")
#     elif t < 20:  #
#         print(t, "저온")

# temps = [25, 32, 28, 35, 27]
# biggest = temps[0]
# for t in temps:
#     if t > biggest:
#         biggest = t  # 더 크면 갱신
# print(biggest)  # 35

# temps = [25, 32, 28, 35, 27]
# high = []
# for t in temps:
# 	if t > 30:
# 		high.append(t)
# print(high)

#! 리스트_데이터_처리 실습문제
# * 실습 1번
temps = [25, 32, 28, 35, 19, 31, 27]
for i in temps:
    if i > 30:
        print("고온:", i)

# # * 실습 2번
# optime = [3, 8, 12, 6, 10, 4, 9]
# for i in optime:
#     if i >= 5 and i <= 10:
#         print(i)

# # * 실습 3번

temps = [25, 31, 28, 36, 27, 31, 29]
total = 0
count = 0
for t in temps:
    if t > 30:
        total += t
        count += 1
print("고온 평균: ", total / count)

# * 실습 4번
temps = [25, 32, 28, 35, 27, 31, 24, 33]
new = []

for i in temps:
    if i > 30:
        new.append(i)
print(new)
print(len(new))

# * 실습 5번

celsius = [25, 26, 24, 28, 27]  # 섭씨 리스트
fahrenheit = []  # 결과를 담을 빈 리스트
for c in celsius:  # 섭씨를 하나씩 꺼냄
    f = c * 1.8 + 32  # 화씨로 계산
    fahrenheit.append(f)  # 결과를 추가

print("화씨:", fahrenheit)  # [77.0, 78.8, 75.2, 82.4, 80.6]
print("=" * 30)

# *실습  6번
temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]  # 온도 리스트
total = 0  # 전체 합계
high = []  # 고온 값을 담을 리스트
for t in temps:  # 값을 하나씩 꺼냄
    total += t  # 모든 값을 누적
    if t > 30:  # 30 초과인지 검사
        high.append(t)  # 고온 값만 추가

average = total / len(temps)  # 전체 평균: 300 / 10
print(f"전체평균: {average}")

high_total = 0  # 고온 합계
for t in high:  # 고온 값을 하나씩 꺼냄
    high_total += t  # 누적
high_average = high_total / len(high)  # 고온 평균: 167 / 5

print("전체 평균:", average)  # 30.0
print("고온 개수:", len(high))  # 5
print("고온 평균:", high_average)  # 3
