# ? 07-03 실습 4. 센서 분석 함수 세트 만들기 (쉬운 버전)
# 예상 결과: 85.0 정상


# * 01. 센서값 리스트를 받아 평균을 return하는 함수  (PDF 36쪽)
def average(values):
    return sum(values) / len(values)


# * 02. 평균과 기준값 limit를 받아 상태를 return하는 함수  (PDF 13쪽)
# *     limit=90 → 값을 안 주면 90을 쓴다 (기본값)
def status(avg, limit=90):
    if avg > limit:
        return "경고"
    return "정상"


values = [78, 92, 85]

# * 03. 평균을 구해 변수에 담고, 그 변수를 status에 넘긴다  (PDF 38~39쪽)
avg = average(values)
state = status(avg)

# * 04. 평균과 상태를 한 줄에 출력
print(avg, state)
