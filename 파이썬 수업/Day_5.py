# a = "ready"
# a.upper()
# print(a.upper())

# b = "WARNING"
# print(b.lower())

# c = "kim chul soo"
# print(c.title())

# status1 = "Fault"
# status2 = "FAULT"

# print(status1 == status2)
# print(status1.lower() == status2.lower())

# a1 = "ABC"
# a2 = "abc"
# a3 = "Abc"
# print(a1.insupper(), a2.insupper(), a3.insupper())

s1 = "ABC"
s2 = "abc"
s3 = "Abc"

print(s1.isupper(), s2.isupper(), s3.isupper())
print(s1.islower(), s2.islower(), s3.islower())

#* =======실습6번======
filename = "Sensor_LOG.CSV"
lower_name = filename.lower()

print(lower_name.startswith("sensor"))
print(lower_name.endswith(".csv"))

#* =======실습7번======

text = " 가동중 "
clean_text = text.strip()
print("[",clean_text,"]")
print("["+clean_text+"]")

level = " WARNING "
clean_level = level.strip().lower()
print(clean_level)

text = " 경보 " 
text.strip()
print("["+text+"]")
text = text.strip()
print("["+text+"]")

# 01 '설비 정상 가동' 저장
status = "설비 정상 가동"

# 02 '정상'을 '점검'으로 바꿔 출력
updated_status = status.replace("정상", "점검")
print(updated_status)
