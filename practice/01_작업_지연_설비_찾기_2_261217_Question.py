# ? 02_01~06_02 종합 실습  |  문제 1. 작업 지연 설비 찾기  ★★★☆☆

# * 다음 교대조에 점검을 요청할 설비는 무엇일까요?
# * 작업 시간이 20.8초를 넘으면 지연으로 봅니다. 정확히 20.8초면 지연이 아닙니다. 초과
# * 같은 설비에서 지연이 2회 이상 발생하면 점검을 요청합니다. 연속일 필요는 없습니다.

# * 첫째 줄에는 설비 ID를 키로, 지연 횟수를 값으로 하는 딕셔너리를 출력하세요.
# * 지연이 0회인 설비도 포함하세요. 딕셔너리의 키 순서는 자유입니다.
# * 둘째 줄에는 이 딕셔너리에서 고른 점검 대상 ID를 오름차순 리스트로 출력하세요.

"""
[주어진 데이터의 예상 출력]
지연 횟수 {'DIE-A-01': 4, 'DIE-B-01': 2, 'DIE-B-02': 2, 'DIE-A-02': 1, 'DIE-C-01': 0}
점검 대상 ['DIE-A-01', 'DIE-B-01', 'DIE-B-02']
"""

# 문자열 하나가 작업 한 건입니다. 내용이 같아도 서로 다른 작업입니다.
records = [
    "DIE-A-01,20.7",
    "DIE-B-01,20.7",
    "DIE-B-01,20.8",
    "DIE-B-02,20.6",
    "DIE-A-01,20.6",
    "DIE-A-01,20.6",
    "DIE-A-01,20.9",
    "DIE-A-01,20.9",
    "DIE-B-02,20.9",
    "DIE-A-01,20.8",
    "DIE-B-01,21.0",
    "DIE-A-01,20.8",
    "DIE-A-02,20.8",
    "DIE-A-02,20.9",
    "DIE-B-02,20.8",
    "DIE-B-01,20.9",
    "DIE-A-01,20.9",
    "DIE-A-02,20.7",
    "DIE-A-01,20.9",
    "DIE-B-02,20.8",
    "DIE-B-02,20.9",
    "DIE-B-02,20.7",
    "DIE-B-02,20.8",
    "DIE-B-02,20.7",
    "DIE-C-01,20.7",
]
time_limit = 20.8
min_delays = 2

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 설비 ID나 기록 순서가 달라져도 동작해야 합니다.


delay_counts = {}  # * 빈딕셔너리 만들기 설비 ID(eq_id), 지연횟수를 담을곳

for record in records:
    # * 쉼표 기준으로 둘로 나누기 시간과 설비 아이디로 나눠줌
    eq_id, time_text = record.split(",")
    work_time = float(time_text)  # * 비교를위해 문자열을 실수로 저장

    if eq_id not in delay_counts:  # *아직 없는 키에 += 1을 하면 KeyError
        delay_counts[eq_id] = 0

    if work_time > time_limit:
        delay_counts[
            eq_id
        ] += 1  # *작업 시간이 20.8초를 넘으면, 그 설비의 횟수에 1을 더해줌

targets = []
for (
    eq_id,
    count,
) in delay_counts.items():  # * 완성된 딕셔너리에서 (eq_id, 지연 횟수)를 한 쌍씩 꺼내기
    if count >= min_delays:
        targets.append(eq_id)  # * count 2이상 마다 targets리스트에 저장

targets.sort()

print("지연 횟수", delay_counts)
print("점검 대상", targets)
