# ? 종합 실습  |  문제 3. 제품 검사 결과 분석

# * 제품을 검사한 순서대로 결과를 기록했습니다. P와 p는 합격, F와 f는 불합격입니다.
# * 기록 양쪽의 공백은 검사 결과에 포함하지 않습니다. 검사 수량은 매번 달라질 수 있습니다.

# * 아래 기준을 적용하여 제품 검사 결과를 출력하세요.

# * [판정 및 표시 기준]
# * • 전체 제품 중 불합격한 비율이 30% 이상이거나 불합격이 2회 이상 연속으로
# *   발생하면 추가 검사가 필요합니다.
# * • 불합격률은 소수점 첫째 자리까지 표시합니다.
# * • 첫 번째 제품의 순번은 1입니다. 모든 제품이 합격했다면 최초 불합격 제품
# *   순번은 0으로 표시합니다.

"""
[출력 예시]
[제품 검사 결과]
전체 검사 수량: 10개
합격 수량: 8개
불합격 수량: 2개
불합격률: 20.0%
최초 불합격 제품 순번: 3
연속 불합격 발생 여부: True
추가 검사 필요 여부: True
"""

# 주어진 데이터
result = "  pPFFpPppPp  "

# 아래에 풀이를 작성하고 "PFPFPPFPPP"와 "  pPPp  "로도 확인해 보세요.

result = "  pPFFpPppPp  "
result = result.strip().upper()  # * 공백제거 대문자화
print(result)

total = len(result)  # * 결과의 길이는 전체 검사 수량
print(total)
# * 합불 수량
passcount = result.count("P")
failcount = result.count("F")

# *불합격률
failpct = failcount / total * 100

firstfail = result.find("F") + 1  # * 2번째 부터 나오기때문에 +1 해준다

contfail = "FF" in result

check = failpct >= 30 or contfail

print("[제품 검사 결과]")
print(f"전체 검사 수량: {total}개")
print(f"합격 수량: {passcount}개")
print(f"불합격 수량: {failcount}개")
print(f"불합격률: {failpct}%")
print(f"최초 불합격 제품 순번: {firstfail}")
print(f"연속 불합격 발생 여부: {contfail}")
print(f"추가 검사 필요 여부: {check}")
