def sort_grades(grades):
    grades.sort(reverse=True)
    return grades

grades = [78, 90, 65, 88, 72]

print("Sorted Grades:")
print(sort_grades(grades))