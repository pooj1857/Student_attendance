from django.shortcuts import render, redirect
from .models import Student, Subject, Attendance

def home(request):
    total_students = Student.objects.count()
    total_subjects = Subject.objects.count()

    present = Attendance.objects.filter(status=True).count()
    absent = Attendance.objects.filter(status=False).count()

    recent_attendance = Attendance.objects.select_related(
        'student', 'subject'
    ).order_by('-date')[:5]

    context = {
        'total_students': total_students,
        'total_subjects': total_subjects,
        'present': present,
        'absent': absent,
        'recent_attendance': recent_attendance,
    }

    return render(request, 'attendance/home.html', context)


def student_list(request):
    students = Student.objects.all()

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')

    if search:
        students = students.filter(
            name__icontains=search
        ) | students.filter(
            roll_number__icontains=search
        )

    if status == 'present':
        students = students.filter(attendance__status=True).distinct()

    elif status == 'absent':
        students = students.filter(attendance__status=False).distinct()

    return render(
        request,
        'attendance/student_list.html',
        {
            'students': students,
            'search': search,
            'status': status,
        }
    )


def add_student(request):

    if request.method == "POST":
        name = request.POST.get("name")
        roll_number = request.POST.get("roll_number")
        email = request.POST.get("email")

        Student.objects.create(
            name=name,
            roll_number=roll_number,
            email=email
        )

        return redirect('student_list')

    return render(
        request,
        'attendance/add_students.html'
    )


def attendance_list(request):
    attendances = Attendance.objects.all()

    return render(
        request,
        'attendance/attendance_list.html',
        {'attendances': attendances}
    )


def mark_attendance(request):

    students = Student.objects.all()
    subjects = Subject.objects.all()

    if request.method == "POST":

        student_id = request.POST.get("student")
        subject_id = request.POST.get("subject")
        date = request.POST.get("date")
        status = request.POST.get("status")

        student = Student.objects.get(id=student_id)
        subject = Subject.objects.get(id=subject_id)

        Attendance.objects.create(
            student=student,
            subject=subject,
            date=date,
            status=(status == "Present")
        )

        return redirect('mark_attendance')

    return render(
        request,
        'attendance/mark_attendance.html',
        {
            'students': students,
            'subjects': subjects
        }
    )