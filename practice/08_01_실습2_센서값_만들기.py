# ? 08-01 실습 2. 표준 라이브러리로 센서값 만들기
# 예상 결과 (실행할 때마다 달라짐):
# 49
# 7.0


# * 01. random과 math 모듈을 가져오기  (PDF 9쪽 — import는 맨 위에 모아 적기)
import random
import math


# * 02. randint로 1~100 무작위 정수 만들어 출력  (PDF 21쪽 — 양 끝 1과 100도 포함)
value = random.randint(1, 100)
print(value)


# * 03. math.sqrt로 그 값의 제곱근 구해 출력  (PDF 19~20쪽)
root = math.sqrt(value)
print(root)


# * 04. 여러 번 실행해 보기 → 실행할 때마다 센서값과 제곱근이 바뀜
