from django.shortcuts import render
def students(request):
    name = "Namitha"
    marks = 100
    return render(request,"students.html",{"names":name,"marks":marks})


def home(request):
    context = {
        "teacher_name": "Namitha",
        "course": "Python Full Stack",
        "total_students": 4,
    }

    return render(request, "home.html", context)


def teacher_list(request):
    teachers = ["Keerthy","Jasir" ,"Roshan","Aswani","Reshma","Anjana"]
    context = {"teachers":teachers}
    return render (request,"teacher_list.html",context)



def student_list(request):
    students = [
        {
            "id": 1,
            "name": "Anu",
            "course": "Python",
            "marks": 85,
        },
        {
            "id": 2,
            "name": "Rahul",
            "course": "Django",
            "marks": 72,
        },
        {
            "id": 3,
            "name": "Meera",
            "course": "Python",
            "marks": 42,
        },
        {
            "id": 4,
            "name": "Arjun",
            "course": "Django",
            "marks": 95,
        },
    ]
    # students =[]

    context = {
        "students": students,
    }

    return render(request, "students_list.html", context)



# template inheritance

def homes(request):
    return render(request, 'inheritance/home.html')

def about(request):
    return render(request, 'inheritance/about.html')

