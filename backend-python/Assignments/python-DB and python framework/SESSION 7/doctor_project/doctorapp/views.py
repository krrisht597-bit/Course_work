from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import DoctorForm
from .models import Doctor


def create_doctor(request):
    """
    Handles Doctor creation.
    - GET: shows an empty form (auto-generated from Doctor model)
    - POST: validates form data and saves it into the Doctor model
    """
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            # form.save() directly writes validated data to the Doctor table
            doctor = form.save()
            messages.success(request, f"Doctor '{doctor.name}' added successfully!")
            return redirect('doctor_list')
    else:
        form = DoctorForm()

    return render(request, 'doctorapp/doctor_form.html', {'form': form, 'title': 'Add Doctor'})


def update_doctor(request, pk):
    """
    Edits an existing doctor record using the same ModelForm,
    but bound to an existing instance.
    """
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, "Doctor details updated successfully!")
            return redirect('doctor_list')
    else:
        form = DoctorForm(instance=doctor)

    return render(request, 'doctorapp/doctor_form.html', {'form': form, 'title': 'Update Doctor'})


def doctor_list(request):
    doctors = Doctor.objects.all().order_by('-created_at')
    return render(request, 'doctorapp/doctor_list.html', {'doctors': doctors})


def delete_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.delete()
        messages.success(request, "Doctor deleted successfully!")
        return redirect('doctor_list')
    return render(request, 'doctorapp/doctor_confirm_delete.html', {'doctor': doctor})
