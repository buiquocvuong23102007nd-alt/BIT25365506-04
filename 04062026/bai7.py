students = {
    "An": 8,
    "Bình": 7,
    "Cường": 9
}

def average_score(data):
    return sum(data.values()) / len(data)

print("Điểm trung bình:", average_score(students))