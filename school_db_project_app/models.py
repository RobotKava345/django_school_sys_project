from pyclbr import Class

from django.db import models

# Create your models here.
class Subject(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} {self.surname}"



class Group_of_students(models.Model):
    name = models.CharField(max_length=100)
    students = models.ManyToManyField('Student')
    year = models.IntegerField()
    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    

    def __str__(self):
        return self.name

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.CharField(max_length=2)

    def __str__(self):
        return f"{self.student.name} - {self.subject.name}: {self.grade}"
    
class Schedule(models.Model):
    group_of_students_name = models.ForeignKey(Group_of_students, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    day_of_week = models.CharField(max_length=10)
    time = models.TimeField()

    def __str__(self):
        return f"{self.group_of_students_name.name} - {self.subject.name} on {self.day_of_week} at {self.time}"