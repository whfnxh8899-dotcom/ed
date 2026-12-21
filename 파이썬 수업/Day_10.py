# * 실습1번


# def start_check():
#     print("점검을 시작합니다")


# start_check()
# start_check()


# * 실습 2번


# def check_guide():
#     print("온도를 확인합니다")
#     print("압력을 확인합니다")
#     print("결과를 기록합니다")


# print("압축기A")
# check_guide()
# print("펌프1")
# check_guide()

# * 실습 3번


# def hello():
#     print("안녕하세요")


# hello()  # 안녕하세요
# hello()  # 안녕하세요  → 총 2번

# * 실습 4번


# def print_line():
#     print("=" * 20)


# def print_guide():
#     print("점검을 시작합니다")
#     print("장비를 착용하세요")


# for name in ["압축기A", "펌프1"]:
#     print_line()
#     print(name)
#     print_guide()


# def check(name):
#     print(name + " 점검 시작")


# check("압축기A")
# check("펌프1")


# def report(name, temp):
#     print(name, temp, "도")


# report("모터", 78)  # 모터 78 도
# report("펌프", 92)  # 펌프 92 도

# report(temp=78, name="모터")  # 모터 78 도 (순서 무관)
# report("펌프", temp=92)  # 위치 먼저, 키워드 나중 → 가능


def calc_average(a, b):
    return (a + b) / 2  # print가 아니라 return


avg = calc_average(80, 90)  # 변수에 담기
print(avg)  # 85.0
print(avg + 5)  # 90.0 (담은 값을 이어 씀)
