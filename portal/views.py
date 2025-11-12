from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm

# Create your views here.
def home(request):
    student_count = Student.objects.count()
    course_count = Course.objects.count()

    context = {
        "student_count": student_count,
        "course_count": course_count,
    }
    return render(request, "portal/home.html", context)

def student(request):
    student = Student.objects.all()
    context = {
        "student" : student,
                }
    return render(request, "portal/student.html", context)

def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    enrollments = Enrollment.objects.filter(Student=student)
    context = {
        "student" : student,
        "enrollment" : enrollments,
        "total_courses" : enrollments.count()
    }
    return render(request, "portal/student_detail.html", context)


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "portal/student_form.html", {"form": form, "action": "Add"})

def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("course_list")
    else:
        form = CourseForm()
    return render(request, "portal/course_form.html", {"form": form, "action": "Add"})

def student_edit(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "portal/student_form.html", {"form": form, "action": "Edit"})

def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        student.delete()
        return redirect("student_list")
    return render(request, "portal/student_delete.html", {"student": student})

def course_delete(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == "POST":
        course.delete()
        return redirect("course_list")

    return render(request, "portal/course_delete.html", {"course": course})

def course(request):
    course = Course.objects.all()
    context = {
        "courses" : course
    }
    return render(request, "portal/course.html",  context)

def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, "portal/course_detail.html", {"course": course})

def course_edit(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect("course_list")
    else:
        form = CourseForm(instance=course)
    return render(request, "portal/course_form.html", {"form": form, "action": "Edit"})
