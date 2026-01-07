from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Patient, Doctor, Appointment, Invoice


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("patient_dashboard")
        else:
            return render(request, "login.html", {"error": "Invalid Login"})

    return render(request, "login.html")



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Patient

@login_required
def patient_dashboard(request):
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        return redirect('login')  # admin ya non-patient user

    appointments = Appointment.objects.filter(patient=patient)
    invoices = Invoice.objects.filter(patient=patient)

    return render(request, 'patient_dashboard.html', {
        'patient': patient,
        'appointments': appointments,
        'invoices': invoices
    })
def patient_dashboard(request):
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        return redirect('login')  # admin ya non-patient user

    return render(request, 'patient_dashboard.html', {
        'patient': patient
    })


@login_required
def book_appointment(request):
    patient = Patient.objects.get(user=request.user)
    doctor = Doctor.objects.first()  # TEMP doctor

    Appointment.objects.create(
        patient=patient,
        doctor=doctor,
        appointment_type="General Checkup",
        status="Booked"
    )

    return redirect("patient_dashboard")


def logout_view(request):
    logout(request)
    return redirect("login")
