from django.shortcuts import render
from django.http import HttpResponse
from .forms import BookingForm,FeedbackForm


from .models import Departments, Doctors,Booking,Feedback

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def booking(request):
    if request.method == "POST":
        form= BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'confirmation.html')
    form= BookingForm()
    di_form = {
       'form': form 
    }
    return render(request, 'booking.html',di_form)

def doctors(request):
    di_doctors = {
        'doctors': Doctors.objects.all()
    }
    return render(request, 'doctors.html', di_doctors)

def contact(request):
    return render(request, 'contact.html')

def department(request):
    di = {
        'dept': Departments.objects.all()
    }
    return render(request, 'department.html', di)
def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')
    else:
        form = FeedbackForm()

    return render(request, 'about.html', {'form': form})


