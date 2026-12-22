# ? 2026.12.21 실습  |  07_03 실습 1. 프레스 알림 기준 비교를 함수로 바꾸기
# ? 원본            |  02_01~06_02 종합 실습 문제 2 (02_프레스_알림_기준_비교.py)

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

# ── 07_03 실습 1 · 06_02 풀이를 함수로 바꾸기 ─────────────────
# * 함수는 필요한 값을 매개변수로 받아 결과를 return만 한다.
# * 출력(print)은 함수 밖에서 한다.


# * 측정값 목록과 기준값을 받아, 절댓값이 기준값을 초과하는 설비 ID 셋을 return
def find_targets(readings, limit):
    targets = set()
    for press_id, value in readings:
        # * 값이 limit보다 크거나 -limit보다 작으면 = 절댓값이 limit 초과
        if value > limit or value < -limit:
            targets.add(press_id)
    return targets


# * 점검 대상 셋과 이상 설비 셋을 받아 (발견 대수, 놓친 설비 목록)을 return
def check_result(targets, faults):
    # * intersection(교집합) → 점검했고 실제로 이상인 설비
    found = targets.intersection(faults)
    # * difference(차집합) → 이상인데 점검 대상에서 빠진(놓친) 설비
    missed = sorted(faults.difference(targets))
    return len(found), missed


# * 이전/새 점검 대상과 이상 설비 셋을 받아 추가된 설비를 (이상 목록, 정상 목록)으로 return
def split_added(old_targets, new_targets, faults):
    added = new_targets.difference(old_targets)
    added_fault = sorted(added.intersection(faults))
    added_normal = sorted(added.difference(faults))
    return added_fault, added_normal


# *  기준값을 키, 점검 대상 ID 셋을 값으로 하는 딕셔너리 만들기
targets = {
    current_limit: find_targets(readings, current_limit),
    new_limit: find_targets(readings, new_limit),
}

old_targets = targets[current_limit]  # * 0.20 기준 점검 대상 → 3대
new_targets = targets[new_limit]  # * 0.15 기준 점검 대상 → 5대

old_found, old_missed = check_result(old_targets, faults)
new_found, new_missed = check_result(new_targets, faults)
added_fault, added_normal = split_added(old_targets, new_targets, faults)

print(
    f"{current_limit:.2f} 기준  점검 {len(old_targets)}대 / 발견 {old_found}대 / 놓친 설비 {old_missed}"
)
print(
    f"{new_limit:.2f} 기준  점검 {len(new_targets)}대 / 발견 {new_found}대 / 놓친 설비 {new_missed}"
)
print(f"추가 점검  이상 {added_fault} / 정상 {added_normal}")
