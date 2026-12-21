# age = int(input("나이: "))

# if age >= 19:
#     print("성인입니다")
# else:
#     print("미성년자입니다")


# # *실습 2번
# temp = int(input("온도: "))

# if temp > 80:
#     print("위험")
# elif temp > 60:
#     print("주의")
# else:
#     print("정상")

# *실습3번

# correct_id = "admin"
# correct_pw = "1234"

# user_id = input("아이디: ")
# user_pw = input("비밀번호: ")

# if user_id == correct_id and user_pw == correct_pw:
#     print("로그인 성공")
# else:
#     print("로그인 실패")

# temp = float(input("온도: "))
# vib = float(input("진동: "))
# current = float(input("전류: "))

# if temp > 80 or vib > 4.0:
#     print("위험: 즉시 정지")
# else:
#     if current > 60 and temp > 70:
#         print("주의: 부하 점검")
#     elif vib > 2.5:
#         print("주의: 진동 관찰")
#     else:
#         print("정상")

# log = input("로그: ").strip().upper()

# if not log.startswith("ST="):
#     print("형식 오류")
# else:
#     state = log[3:].strip()

#     if state == "NORMAL":
#         print("정상")
#     elif state == "WARN" or state == "WARNING":
#         print("주의")
#     elif state == "":
#         print("미입력")
#     else:
#         print("미등록")

#! 리스트 만들기

# * append
# temps = [25, 26, 24]
# temps.append(28)
# temps.append(27)
# print(temps)

# temps.insert(3, 99)
# print(temps)

# * 실습 1번
temps = [25, 26, 24, 27, 26]
print(temps)  # [25, 26, 24, 27, 26]
print(len(temps))  # 5

empty = []
print(len(empty))  # 0

# * 실습 2번

temps = [22, 24, 27, 29, 26, 23]
print(temps[0])  # 22
print(temps[2])  # 27
print(temps[-1])  # 23

# *실습 3번

output = [120, 95, 130, 110, 88, 102]
first = output[0]
last = output[-1]

print(first + last)  # 222
print((first + last) / 2)  # 111.0
print(output)

# * 실습 4번
temps = [22, 24, 27, 29, 26, 23, 25, 28, 30, 21]
front = temps[:3]

print(front)  # [22, 24, 27]
print(temps[-3:])  # [28, 30, 21]
print(len(front))  # 3

# * 실습 5번
hours = [3, 4, 5, 6, 5, 4, 6, 7, 8, 7, 5, 3]
first = hours[:6]
second = hours[6:]

print(first)  # [3, 4, 5, 6, 5, 4]
print(second)  # [6, 7, 8, 7, 5, 3]
print(len(first), len(second))  # 6 6

# * 실습 6번

temps = [25, 26, 240, 28, 27]
print(240 in temps)  # True

i = temps.index(240)  # 2
temps[i] = 24

print(temps)  # [25, 26, 24, 28, 27]
print(240 in temps)  # False

# * 실습 7번

temps = []

temps.append(30)
print(temps)  # [30]

temps.insert(0, 28)
print(temps)  # [28, 30]

temps.extend([31, 32])
print(temps)  # [28, 30, 31, 32]

# * 실습 8번

temps = [25, 26, 999, 24, 28, 26]

temps.remove(999)
print(temps)  # [25, 26, 24, 28, 26]

x = temps.pop(1)
print(x)  # 26

del temps[0]
print(temps)  # [24, 28, 26]

# * 실습 9번

temps = [27, 24, 30, 22, 26, 24, 28]

temps.sort()
print(temps)  # [22, 24, 24, 26, 27, 28, 30]

temps.reverse()
print(temps)  # [30, 28, 27, 26, 24, 24, 22]

print(temps.count(24))  # 2
print(temps.index(24))  # 4

#!=========for교육==========
