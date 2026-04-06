d1 = float(input("Điểm môn 1: "))
d2 = float(input("Điểm môn 2: "))
d3 = float(input("Điểm môn 3: "))

avg = (d1 + d2 + d3) / 3
print("Điểm trung bình:", avg)

if avg >= 8:
    print("Giỏi")
elif avg >= 6.5:
    print("Khá")
elif avg >= 5:
    print("Trung bình")
else:
    print("Yếu")