student = []

while True:
    print("\n 1. Add student \n2. View one \n 3. View all \n 4. Exit")

    ch = int(input("Enter your choice :- "))

    if ch == 1:
        student.append((input("Roll no. : "), input("Name :")))
        print("Student added")

    elif ch == 2:
        roll = input("Enter roll no. :")
        found = False
        for r, n in student:
            if r == roll:
                print("name :", n)
                found = True
                break
        if not found:
            print("not found")

    elif ch == 3:
        for r, n in student:
            print(f" Roll {r}, name : {n}")

    elif ch == 4:
        break

    else :
        print("invalid choice")