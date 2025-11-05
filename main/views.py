from django.shortcuts import render, redirect, get_object_or_404
import datetime
from .forms import RejaForm

from .models import Student, Reja


def index_view(request):
    context = {
        'now': datetime.datetime.now()
    }
    return render(request, 'index.html', context)


def studentlar_view(request):
    studentlar = Student.objects.all()
    context = {
        'studentlar': studentlar
    }
    return render(request, 'studentlar.html', context)

def rejalar_view(request):

    form = RejaForm()
    if request.method == "POST":
        form = RejaForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect("/rejalar/")

    rejalar = Reja.objects.all()
    context = {
        'rejalar': rejalar,
        'form': form
    }
    return render(request, 'rejalar.html', context)

def reja_ochirish_view(request, reja_id):
    reja = get_object_or_404(Reja, id=reja_id)
    reja.delete()
    return redirect('rejalar')


def bajarilmagan_rejalar_view(request):
    rejalar = Reja.objects.filter(bajarildi=False)
    return render(request, 'bajarilmagan_rejalar.html', {'rejalar': rejalar})

# Kamida 3-kurs bo'lgan talabalar
def bitiruvchilar_view(request):
    talabalar = Student.objects.filter(kurs__gte=3)
    return render(request, 'bitiruvchilar.html', {'talabalar': talabalar})

def kattalar_view(request):
    talabalar = Student.objects.filter(yosh__gt=20)
    return render(request, 'kattalar.html', {'talabalar': talabalar})

# 9. Bitiruvchi talabalar (3-kurs va undan yuqori) ga tegishli barcha rejalar
def bitiruvchilar_rejalari_view(request):
    bitiruvchilar = Student.objects.filter(kurs__gte=3)
    rejalar = Reja.objects.filter(student__in=bitiruvchilar)
    return render(request, 'bitiruvchilar_rejalari.html', {'rejalar': rejalar})

# 10. Tanlangan bitta talabaning barcha rejalari
def talaba_rejalari_view(request, talaba_id):
    student = get_object_or_404(Student, id=talaba_id)
    rejalar = Reja.objects.filter(student=student)
    return render(request, 'talaba_rejalari.html', {'student': student, 'rejalar': rejalar})
