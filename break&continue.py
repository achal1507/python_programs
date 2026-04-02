students = ["Achal","Shweta","Prachi","Punam","Shrutika"]

for student in students:
    if student == "Shweta":
        break;
    print(student)


for student in students:
    if student == "Punam":
        continue;
    print(student)