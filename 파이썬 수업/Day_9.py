# * 튜플 실습 1번

# sensor = ("모니터온도", 78)
# print(sensor[0])
# print(sensor[1])
# print(sensor)
# name, value = sensor
# print(name, value)

# * 실습 2번
# sensor = [("모터온도", 78), ("회전속도", 95), ("펌프압력", 92)]
# for name, value in sensor:
#     print(name, value)
#     if value > 90:
#         print("경고")

# # * 실습 3번
# sensors = [
#     ("모터온도", 78, (3, 5)),
#     ("베어링진동", 0.5, (8, 2)),
#     ("펌프압력", 95, (5, 7)),
# ]

# selected = []
# for name, value, (x, y) in sensors:
#     print(name, x, y)
#     if x <= 5:
#         selected.append(name)

# print(f"x≤5 센서만: {','.join(selected)}")

# # *실습 4
# logs = ["S01", "S02", "S01", "S03", "S02"]
# unique = set(logs)

# print(sorted(unique))
# print("종류 수:", len(unique))

# # *실습 5
# line_a = {"S01", "S02", "S03", "S05"}
# line_b = {"S03", "S04", "S05"}

# #! {}()[] 차이

# print("공통:", line_a.intersection(line_b))
# print("A만:", line_a.difference(line_b))
# print("B만:", line_b.difference(line_a))

# # * 실습 6

# yesterday = {"S01", "S02", "S03"}
# today = {"S02", "S03", "S05"}

# print("신규 이상:", today.difference(yesterday))
# print("지속 이상:", today.intersection(yesterday))

# values = {"모터온도": 95, "압력": 88}
# limits = {"모터온도": 90, "압력": 90}
# for name, value in values.items():
#     if value > limits[name]:
#         print(name, "경고")

#! =================== 딕셔너리 실습 ==================
print("=================== 딕셔너리 실습 ==================")
# 실습 1번
# sensors = {"온도": 78, "진동": 0.5}

# print(sensors["온도"])  # 조회
# sensors["압력"] = 95  # 추가
# sensors["진동"] = 0.7  # 수정
# print(sensors)

# print(sensors.get("습도", 0))  # 없는 키는 기본값
# print("온도" in sensors)  # 키 존재 확인

# * 실습 2번

# sensors = {"온도": 78, "진동": 0.5}    # 기존 데이터
# new_data = {"온도": 82, "압력": 95}    # 새로 들어온 데이터

# sensors.update(new_data)        # 온도는 수정, 압력은 추가
# del sensors["진동"]             # "진동" 키와 값을 삭제

# print(sensors)                  # {'온도': 82, '압력': 95}
# print("센서 수:", len(sensors))  # 남은 쌍의 개수 2 출력

# * 실습 3번

# sensors = {"온도": 78, "압력": 95, "습도": 57}  # 측정값 저장

# avg = sum(sensors.values()) / len(sensors)
# print(f"평균:{avg:.1f}")

# max_name = ""
# max_value = None
# for name, value in sensors.items():
#     if max_value is None or value > max_value:
#         max_name, max_value = name, value

# print("최댓값 센서:", max_name, max_value)

# * 실습 4번

# names = ["온도", "진동", "압력"]  # 키로 쓸 리스트
# values = [78, 0.5, 95]  # 값으로 쓸 리스트

# sensors = dict(zip(names, values))  # 같은 순서끼리 짝지어 딕셔너리로 변환
# print(sensors)  # 딕셔너리 전체 출력

# for name, value in sensors.items():  # 키와 값을 한 쌍씩 꺼냄
#     print(name, value)  # 이름과 값 출력

# * 실습 5번
values = {"온도": 92, "진동": 0.5, "압력": 95}  # 측정값
limits = {"온도": 90, "진동": 1.0, "압력": 100}  # 센서별 임계값

warning = []
for name, value in values.items():
    if value > limits[name]:
        warning.append(name)

print("경고센서", warning)

# * 실습 6번
machines = {
    "1번장비": {"값": 78, "상태": "정상"},
    "2번장비": {"값": 95, "상태": "경고"},
}

print(machines["2번장비"]["값"])

for name, info in machines.items():
    if info["상태"] == "경고":
        print(name, "점검 필요")

# * 실습 7번
rows = ["온도,78", "압력,95", "진동,0.5"]  # "이름,값" 형태의 문자열들

sensors = {}  # 빈 딕셔너리 생성
for row in rows:  # 한 줄씩 꺼냄
    name, value = row.split(",")  # 쉼표로 나눠 두 변수에 언패킹
    sensors[name] = float(value)  # 값을 실수로 바꿔 저장

print(sensors)  # {'온도': 78.0, '압력': 95.0, '진동': 0.5}

# * 실습 8번

sensors = {"온도": 92, "압력": 110, "습도": 84.5}  # 측정값
limits = {"온도": 90, "압력": 100, "습도": 90}  # 임계값

avg = sum(sensors.values()) / len(sensors)  # 전체 평균 계산
print("평균:", avg)  # 95.5 출력

danger = set()  # 위험 센서를 담을 빈 셋
for name, value in sensors.items():  # 이름과 값을 하나씩 꺼냄
    if value > limits[name]:  # 임계값을 넘으면
        danger.add(name)  # 셋에 이름 추가

print("위험 센서:", sorted(danger))  # 정렬해서 ['압력', '온도'] 출력
