students={}

while True:
    savol=int(input("""
    1 student saqlash:
    2 studentlarni chiqarish:
    3 studentni chiqarish:
    4 studentni o'chirish:
    Buyruqlardan birini tanlang:  """))

    #1
    if savol==1 :
        students_id=input("student ID sini kiriting: ")
        ism=input("student ismini kiriting: ")
        familiya=input("student familiyasini kiriting: ")
        guruh=input("student guruhini kiriting: ")
        students['student id si',students_id]={"ism":ism,"familiya":familiya,"guruh":guruh}
        print(students)
    #2
    elif savol==2:
        for student in students:
            print(f"{student}: {students[student]}")
    #3
    elif savol==3:
        students_id=input("student Id sini kiriting: ")
        students_key=('student Id si',students_id)
        if students_key in students:
            print(f"{students_key}: {students[students_key]}")
        else:
            print("bunaqa student topilmadi")
    #4
    elif savol==4:
        students_id=input("student  Id sini kiriting: ")
        students_key=("student Id si",students_id)
        if students_key in students:
            del students[students_key]
            print(f"{students_key} ochirildi")
        else:
            print("bunaqa student topilmadi")
            break
    else:
        print("notori buyruq kiritildi")