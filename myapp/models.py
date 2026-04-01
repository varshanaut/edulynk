from django.db import models
from django.contrib.auth.models import User


# Create your models here.


class Student(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=50)
    gender=models.CharField(max_length=10)
    photo=models.CharField(max_length=1000)
    college=models.CharField(max_length=300)
    department=models.CharField(max_length=100)
    course=models.CharField(max_length=100)
    semester=models.CharField(max_length=50)
    status=models.CharField(max_length=50,default="pending")
    AUTHUSER=models.OneToOneField(User,on_delete=models.CASCADE)


class Notes(models.Model):
    date=models.DateField()
    note=models.CharField(max_length=100)
    title=models.CharField(max_length=100)


class Report(models.Model):
    date=models.DateField()
    report=models.CharField(max_length=100)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)

class Feedback(models.Model):
    date=models.DateField()
    feedback=models.CharField(max_length=10000)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)

class Complaint(models.Model):
    date=models.DateField()
    complaint=models.CharField(max_length=10000)
    reply=models.CharField(max_length=10000)
    status=models.CharField(max_length=100,default='')
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)

class Academic(models.Model):
    marks=models.CharField(max_length=100)
    attendance=models.CharField(max_length=100)
    courseeng=models.CharField(max_length=100)
    STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)


class Chat(models.Model):
    date = models.DateField()
    chat = models.CharField(max_length=100)
    read = models.CharField(max_length=100,default="pending")
    FROM_ID=models.ForeignKey(User,models.CASCADE,related_name='fromid')
    TO_ID=models.ForeignKey(User,models.CASCADE,related_name='toid')

class QnCategory(models.Model):
    categoryname = models.CharField(max_length=200)

class Question(models.Model):
    date= models.DateField()
    question=models.CharField(max_length=500)
    option1=models.CharField(max_length=500)
    option2=models.CharField(max_length=500)
    option3=models.CharField(max_length=500)
    option4=models.CharField(max_length=500)
    QUESTIONCAT=models.ForeignKey(QnCategory,on_delete=models.CASCADE)


class Answer(models.Model):
    answer=models.CharField(max_length=1000)
    QUESTION=models.ForeignKey(Question,on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)

class Mark(models.Model):
    subjectname = models.CharField(max_length=2000)
    type= models.CharField(max_length=200)
    mark = models.CharField(max_length=200)
    semester = models.CharField(max_length=200)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)


class Artcategory(models.Model):
    categoryname=models.CharField(max_length=200)

class Creativityqn(models.Model):
    artcatqn=models.CharField(max_length=2000)
    option1 = models.CharField(max_length=500)
    option2 = models.CharField(max_length=500)
    option3 = models.CharField(max_length=500)
    option4 = models.CharField(max_length=500)
    ARTCATEGORY= models.ForeignKey(Artcategory, on_delete=models.CASCADE)

class CreativityAnswer(models.Model):
    answer=models.CharField(max_length=1000)
    CREATIVITYQN=models.ForeignKey(Creativityqn,on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
