import datetime
from django.contrib import messages
from django.forms import modelformset_factory
from django.shortcuts import render, redirect, get_object_or_404

from core.forms import ClassRoomFilterForm, AttendanceForm
from core.models import ClassRoom, Registration, AbsenceRecord


# Create your views here.
def _filter_form(request):
    filter_form = ClassRoomFilterForm(request.GET)

    if filter_form.is_valid() and filter_form.cleaned_data.get('class_room'):
        selected_classroom = filter_form.cleaned_data.get('class_room')
    else:
        selected_classroom = ClassRoom.objects.first()
        filter_form = ClassRoomFilterForm(initial={'class_room': selected_classroom})

    registrations = Registration.objects.filter(class_room=selected_classroom) \
        if selected_classroom else Registration.objects.none()

    return filter_form, selected_classroom, registrations


# Create your views here.
def home(request):
    filter_form, selected_classroom, registrations = _filter_form(request)
    today = datetime.date.today()

    # Get existing records for today for these registrations
    existing_records = AbsenceRecord.objects.filter(
        registration__in=registrations,
        data=today
    )
    
    # Create a mapping of registration_id to existing AbsenceRecord
    record_map = {record.registration_id: record for record in existing_records}

    attendance_form_set = modelformset_factory(
        AbsenceRecord,
        form=AttendanceForm,
        extra=0  # We will provide the exact number of forms
    )

    if request.method == "POST":
        formset = attendance_form_set(data=request.POST)
        if formset.is_valid():
            for form in formset:
                registration = form.cleaned_data.get('registration')
                is_absent = form.cleaned_data.get('is_absent')
                
                # Look for an existing record for this registration today
                record = record_map.get(registration.id)
                
                if is_absent:
                    if not record:
                        # Create new record if absent and doesn't exist
                        AbsenceRecord.objects.create(registration=registration, data=today)
                else:
                    if record:
                        # Delete record if marked present but record exists (was absent before)
                        record.delete()
            
            messages.success(request, f"Chamada de hoje salva com sucesso!")
            return redirect('core:home')

    else:
        # Prepare initial data and instances for the formset
        initial_data = []
        for reg in registrations:
            is_absent = reg.id in record_map
            initial_data.append({
                'registration': reg,
                'is_absent': is_absent
            })

        formset = attendance_form_set(
            queryset=AbsenceRecord.objects.none(),
            initial=initial_data
        )
        # We need to manually set the number of forms if using initial with queryset=none
        formset.extra = len(initial_data)

    context = {
        'formset': formset,
        'selected_classroom': selected_classroom,
        'filter_form': filter_form,
        'registrations': registrations
    }

    return render(request, 'core/home.html', context)

def student(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)
    return render(request, 'core/student.html', {'registration': registration})

def absence_analytic(request):
    filter_form, selected_classroom, registrations = _filter_form(request)

    return render(request, 'core/absence_analytic.html', {
        'registrations': registrations,
        'filter_form': filter_form,
        'selected_classroom': selected_classroom,
    })