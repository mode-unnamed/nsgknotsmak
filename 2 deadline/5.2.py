students = [
    ('анна' , 21, 4.5),
    ('петр', 22, 4.2),
    ('мария', 19, 4.8),
    ('иван', 20, 3.9),
    ('олег', 23, 4.6)
]
for s in students:
    if s[1] > 20:
        print(s)
beststudent = students[0]
for s in students:
    if [2] > beststudent[2]:
        beststudent = s
print('лучший студент: ', beststudent)
students.sort()
print('по алфавиту: ', students)