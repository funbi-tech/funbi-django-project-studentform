from django.shortcuts import render
from .forms import StudentForm
from requests import request

def student_view(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            fullname = form.cleaned_data['fullname']
            email = form.cleaned_data['email']
            age = form.cleaned_data['age']
            course = form.cleaned_data['course']

            return render(request, 'course.html', {'form': form})
    else:
        form = StudentForm()
        return render(request, 'course.html', {'form': form})
            

