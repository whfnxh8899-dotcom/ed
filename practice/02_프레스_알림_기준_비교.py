# ? 02_01~06_02 종합 실습  |  문제 2. 프레스 알림 기준 비교  ★★★★☆

# * readings의 각 항목은 (설비 ID, Y축 진동값)입니다.
# * 진동값의 절댓값이 기준값을 초과하는 설비를 점검 대상으로 정합니다.
# * 진동값은 반올림하지 않습니다. 절댓값이 기준값과 같으면 제외합니다.
# * 기준값을 키로, 점검 대상 ID의 셋을 값으로 하는 딕셔너리를 만드세요.

# * 점검 대상과 실제 이상 설비 ID 셋(faults)을 비교해 다음 세 줄만 출력하세요.
# * 1~2행  0.20, 0.15 순으로 점검 대수, 점검 대상 중 이상 설비 대수, 놓친 이상 설비 ID 목록
# * 3행    기준을 0.20에서 0.15로 낮췄을 때 추가된 점검 대상 ID를 이상과 정상으로 구분한 목록
# * 기준값은 소수점 둘째 자리까지 표시하세요.

"""
[주어진 데이터의 예상 출력]
0.20 기준  점검 3대 / 발견 1대 / 놓친 설비 ['PRESS-11', 'PRESS-12']
0.15 기준  점검 5대 / 발견 2대 / 놓친 설비 ['PRESS-12']
추가 점검  이상 ['PRESS-11'] / 정상 ['PRESS-01']
"""

readings = [
    ("PRESS-01", -0.1764),
    ("PRESS-02", 0.1000),
    ("PRESS-03", 0.0103),
    ("PRESS-04", -0.0126),
    ("PRESS-05", 0.2451),
    ("PRESS-06", 0.2131),
    ("PRESS-07", -0.0220),
    ("PRESS-08", -0.0366),
    ("PRESS-09", 0.0883),
    ("PRESS-10", -0.5406),
    ("PRESS-11", -0.1504),
    ("PRESS-12", -0.0071),
]
current_limit = 0.20
new_limit = 0.15

# 실제 이상 설비 ID입니다. 나머지 설비는 정상입니다.
faults = {"PRESS-10", "PRESS-11", "PRESS-12"}

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 각 목록 안에서 설비 ID의 순서는 자유입니다.

# * 기준값을 키, 점검 대상 ID를 담을 빈 셋을 값으로 하는 딕셔너리 만들기
targets = {current_limit: set(), new_limit: set()}

# * 설비를 하나씩 꺼내 두 기준으로 각각 검사하기
for press_id, value in readings:
    # * 0.20 기준: 값이 0.20보다 크거나 -0.20보다 작으면 = 절댓값이 0.20 초과
    if value > current_limit or value < -current_limit:
        targets[current_limit].add(press_id)  # * 0.20 기준 셋에 설비 ID 추가
    if value > new_limit or value < -new_limit:
        targets[new_limit].add(press_id)  # * 0.15 기준 셋에 설비 ID 추가


old_targets = targets[current_limit]  # * 0.20 기준 점검 대상 → 3대
new_targets = targets[new_limit]  # * 0.15 기준 점검 대상 → 5대


# * intersection(교집합) = 양쪽에 모두 있는 것 → 점검했고 실제로 이상인 설비
old_found = old_targets.intersection(faults)
# * difference(차집합) = faults에는 있고 점검 대상에는 없는 것 → 이상인데 놓친 설비
old_missed = sorted(faults.difference(old_targets))
new_found = new_targets.intersection(faults)
new_missed = sorted(faults.difference(new_targets))

print(
    f"{current_limit:.2f} 기준  점검 {len(old_targets)}대 / 발견 {len(old_found)}대 / 놓친 설비 {old_missed}"
)
print(
    f"{new_limit:.2f} 기준  점검 {len(new_targets)}대 / 발견 {len(new_found)}대 / 놓친 설비 {new_missed}"
)


added = new_targets.difference(old_targets)
added_fault = sorted(added.intersection(faults))
added_normal = sorted(added.difference(faults))
print(f"추가 점검  이상 {added_fault} / 정상 {added_normal}")
