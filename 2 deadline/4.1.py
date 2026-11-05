grades = []
grades.append(5)
grades.append(4)
grades.append(3)
grades.append(2)
print('текущие оценки: ', grades)
del grades[0]
del grades[-1]
summa = 0
for grade in grades:
    summa = summa + grade
chetko = summa / len(grades)
print('средний балл: ', chetko)
print('итоговые оценки: ', grades)