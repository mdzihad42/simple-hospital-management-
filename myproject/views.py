from django.shortcuts import render
from myApp.models import*

def doctorPage(request):
    if request.method=="POST":
        name=request.POST.get("name")
        specialization=request.POST.get("specialization")
        phone=request.POST.get("phone")
        email=request.POST.get("email")
        department=request.POST.get("department")
        dept_nm=departmentModel.objects.get(id=department)
        doctorModel.objects.create(
            name=name,
            specialization=specialization,
            phone=phone,
            email=email,
            department=dept_nm
        )
    dept_data=departmentModel.objects.all()
    doctor=doctorModel.objects.all()
    context={
        "dept_data":dept_data,
        "doctor":doctor
    }
    return render(request,"doctor.html",context)
def patientPage(request):
    if request.method =="POST":
        name=request.POST.get("name")
        age=request.POST.get("age")
        gender=request.POST.get("gender")
        phone=request.POST.get("phone")
        address=request.POST.get("address")
        doctor=request.POST.get("doctor")
        
        doctor_d=doctorModel.objects.get(id=doctor)
        patientModel.objects.create(
            name=name,
            age=age,
            gender=gender,
            phone=phone,
            address=address,
            doctor=doctor_d
        )
    doctor_data=doctorModel.objects.all()
    patient=patientModel.objects.all()
    context={
        "doctor_data":doctor_data,
        "patient":patient
    }
    return render(request,"patient.html",context)


def apPage(request):
    if request.method=="POST":
        patient=request.POST.get("patient")
        doctor=request.POST.get("doctor")
        appointment_date=request.POST.get("appointment_date")
        status=request.POST.get("status")
        
        patient_p=patientModel.objects.get(id=patient)
        doctor_dm=doctorModel.objects.get(id=doctor)
        
        
        print(patient,doctor,appointment_date,status,patient_p,doctor_dm)
        
        data=appointmentModel(
            patient=patient_p,
            doctor=doctor_dm,
            appointment_date=appointment_date,
            status=status
        )
        
        data.save()
    patient_data=patientModel.objects.all()
    doctor_data=doctorModel.objects.all()
    
    
    apoint=appointmentModel.objects.all()
    context={
        "patient_data":patient_data,
        "doctor_data":doctor_data,
        "apoint":apoint
    }
    return render(request,"apoint.html",context)