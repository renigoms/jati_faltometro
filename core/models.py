import datetime
from msilib.schema import Property

from django.db import models

# Create your models here.

class Student(models.Model):

    name = models.CharField("Nome", max_length=100, null=False, blank=False)
    registration_number = models.CharField("Número da Matrícula", max_length=100, null=False, blank=False)
    course = models.CharField("Curso", max_length=100, null=False, blank=False)

    def __str__(self):
        return self.name

class Discipline(models.Model):
    name = models.CharField("Nome", max_length=100, null=False, blank=False)
    workload = models.IntegerField("Carga Horária", null=False, blank=False)
    class_hour = models.IntegerField("Horas por Aula", default=4, null=False, blank=False)
    percente_tolerance = models.DecimalField("Percentual de Tolerância",
                                             default=0.25, decimal_places=1,
                                             max_digits=5, null=False, blank=False)

    def __str__(self):
        return self.name

    @Property
    def failure_limit(self):
        return self.workload*self.percente_tolerance


class ClassRoom(models.Model):
    description = models.CharField("Descrição", max_length=100, null=False, blank=False)
    dicipline = models.ForeignKey(Discipline, verbose_name="Disciplina", on_delete=models.CASCADE, null=False, blank=False)

    def __str__(self):
        return self.__dict__

class Registration(models.Model):
    student = models.ForeignKey(Student, verbose_name="Discente", on_delete=models.CASCADE, null=False, blank=False)
    class_room = models.ForeignKey(ClassRoom, verbose_name="Turma", on_delete=models.CASCADE, null=False, blank=False)

    def __str__(self):
        return self.__dict__

    class Meta:
        unique_together = ("student", "class_room")


class AbsenceRecord(models.Model):
    data = models.DateField("data", on_delete=models.CASCADE, default=datetime.date.today)
    registration = models.ForeignKey(Registration, verbose_name="Matricula", on_delete=models.CASCADE, null=False, blank=False)

    def __str__(self):
        return self.__dict__

    class Meta:
        unique_together = ("data", "registration")




