# ? 08-01 실습 1. import 세 방식으로 모듈 가져오기
# 예상 결과:
# 4.0 5
# 4.0 5
# 4.0 5


# * 01. import 모듈명 → 모듈명.기능() 으로 사용  (PDF 9~10쪽)
import math

print(math.sqrt(16), math.ceil(4.2))


# * 02. from 모듈 import 기능 → 모듈명 없이 바로 사용  (PDF 12~13쪽)
from math import sqrt, ceil

print(sqrt(16), ceil(4.2))


# * 03. import 모듈 as 별명 → 별명.기능() 으로 사용  (PDF 14~15쪽)
import math as m

print(m.sqrt(16), m.ceil(4.2))
