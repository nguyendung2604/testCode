students = [
    {"name": "An", "age": 20, "scores": (8, 7, 9)},
    {"name": "Bình", "age": 21, "scores": (6, 5, 7)},
    {"name": "Cường", "age": 19, "scores": (9, 8, 10)}
]


for student in students:
    avg = sum(student["scores"]) / len(student["scores"])
    student["avg"] = avg


top_student = max(students, key=lambda x: x["avg"])


good_students = list(filter(lambda x: x["avg"] >= 7, students))

#reverse=True la giam dan
sorted_students = sorted(students, key=lambda x: x["avg"], reverse=True)


print("Danh sách sau khi thêm avg:")
for s in students:
    print(s)

print("\nSinh viên có điểm trung bình cao nhất:")
print(top_student)

print("\nSinh viên có điểm trung bình >= 7:")
for s in good_students:
    print(s)

print("\nDanh sách sắp xếp giảm dần theo avg:")
for s in sorted_students:
    print(s)