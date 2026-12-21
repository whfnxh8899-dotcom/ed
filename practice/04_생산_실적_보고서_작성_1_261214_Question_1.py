# ? 종합 실습  |  문제 4. 생산 실적 보고서 작성

# * 생산 관리 시스템에서 가져온 파일명과 데이터 한 줄을 바탕으로 보고서를 작성하세요.
# * 데이터에는 생산 라인명, 목표 생산량, 실제 생산량이 이 순서대로 기록되어 있습니다.
# * 각 항목은 세로선(|)으로 구분합니다.

# * [보고서 작성 기준]
# * • 파일명은 앞뒤 공백 없이 소문자로 표시합니다.
# * • 파일명이 prod_로 시작하고 .csv로 끝나면 적합합니다. 대소문자는 구분하지
# *   않으며, 파일명이 적합하지 않아도 보고서의 모든 항목을 출력합니다.
# * • 생산 라인명은 영문자를 대문자로 표시하고 단어 사이를 하이픈(-) 하나로
# *   구분합니다. 단어 수와 단어 사이의 공백 수는 달라질 수 있습니다.
# * • 생산량 차이는 실제 생산량에서 목표 생산량을 뺀 값입니다.
# * • 목표 달성률은 목표 생산량에 대한 실제 생산량의 비율을 백분율로 나타낸 값입니다.
# * • 실제 생산량이 목표 생산량 이상이면 목표를 달성한 것으로 판단합니다.
# * • 생산량과 차이는 소수점 첫째 자리까지, 달성률은 둘째 자리까지 표시합니다.

"""
[출력 예시]
==============================
       생산 실적 보고서
==============================
파일명: prod_20261213.csv
파일명 적합 여부: True
------------------------------
생산 라인: ROLLING-LINE-03
목표 생산량: 1250.0kg
실제 생산량: 1180.5kg
생산량 차이: -69.5kg
목표 달성률: 94.44%
목표 달성 여부: False
==============================
"""

# 주어진 데이터
filename = "  Prod_20261213.CSV  "
raw = "  rolling   line  03 | 1,250kg | 1,180.5kg "

# 추가 확인용 데이터 (사용할 때는 아래 두 줄의 주석을 해제하세요.)
# filename = "  Prod_20261214.txt  "
# raw = "  cooling    07 | 950kg | 1,045kg  "

# 아래에 풀이를 작성하고 추가 확인용 데이터로도 실행해 보세요.


filename = "  Prod_20261213.CSV  "
raw = "  rolling   line  03 | 1,250kg | 1,180.5kg "


filename = filename.strip().lower()
filevalid = filename.startswith("prod_") and filename.endswith(".csv")

parts = raw.strip().split("|")  # * 데이터 분리
linename = "-".join(
    parts[0].strip().upper().split()
)  # * 앞뒤공백제거,대문자,공백을기준으로단어나누(join)구분이어붙이기

# ? 1,250kg과 1,170.5kg은 아직 문자열 이기때문에 제거해 숫자만 남겨 float처리

target = float(parts[1].replace("kg", "").replace(",", ""))
actual = float(parts[2].replace("kg", "").replace(",", ""))

difference = actual - target
achievementrate = actual / target * 100
achieved = actual >= target

print("==============================")
print("       생산 실적 보고서")
print("==============================")
print(f"파일명: {filename}")
print(f"파일명 적합 여부: {filevalid}")
print("------------------------------")
print(f"생산 라인: {linename}")
print(f"목표 생산량: {target}kg")
print(f"실제 생산량: {actual}kg")
print(f"생산량 차이: {difference}kg")
print(f"목표 달성률: {achievementrate}%")
print(f"목표 달성 여부: {achieved}")
print("==============================")
