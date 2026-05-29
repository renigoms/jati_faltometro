from django import forms

from core.models import AbsenceRecord, ClassRoom


class AttendanceForm(forms.ModelForm):

    is_absent = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'attendance-checkbox'})
    )

    class Meta:
        model=AbsenceRecord
        fields=['registration']


class ClassRoomFilterForm(forms.Form):
    class_room =  forms.ModelChoiceField(
        queryset=ClassRoom.objects.all(),
        required=False,
        label='Turma',
        empty_label='Selecione a turma',
        widget=forms.Select(attrs={'onChange': 'this.form.submit()'})
    )