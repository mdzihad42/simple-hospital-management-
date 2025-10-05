
from django.contrib import admin
from django.urls import path
from myproject.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('patient/',patientPage,name="patient"),
    path('doctor/',doctorPage,name="doctor"),
    path('apoint/',apPage,name="apoint")
]
