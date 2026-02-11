from django.shortcuts import render

def studentDashboard(request):
    students = [
        {"name": "raj", "age": 23, "city": "Ahmedabad"},
        {"name": "simran", "age": 22, "city": "Surat"},
        {"name": "ekta", "age": 21, "city": "Mumbai"},
    ]

    return render(
        request,
        "student/studentDashboard.html",
        {"students": students}
    )

def studentRollNo(request):
    students = [
        {"rollno": 101, "name": "Raj", "age": 23, "city": "Ahmedabad"},
        {"rollno": 102, "name": "Jay", "age": 21, "city": "Surat"},
        {"rollno": 103, "name": "Amit", "age": 22, "city": "Vadodara"},
    ]

    return render(
        request,
        "student/studentRollNo.html",
        {"students": students}
    )

def studentmark(request):
    students = [
        {"rollno": 101, "name": "Raj", "marks": 85},
        {"rollno": 102, "name": "Jay", "marks": 90},
        {"rollno": 103, "name": "Amit", "marks": 78},
    ]

    return render(
        request,
        "student/studentMark.html",
        {"students": students}
    )
    