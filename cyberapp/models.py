from django.db import models
from ckeditor.fields import RichTextField


class person(models.Model):
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=30)

class FAQ(models.Model):
    que=models.TextField()
    ans=models.TextField()

class cyber_attacks(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    link=models.URLField()
    def __str__(self):
        return self.title

class latest_news(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    date=models.DateField()
    def __str__(self):
        return self.title

class security_threats(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    def __str__(self):
        return self.name

class lawyer(models.Model):
    name=models.CharField(max_length=50)
    contact=models.IntegerField()
    address=models.TextField()
    firm=models.CharField(max_length=30)
    image=models.ImageField(upload_to="data",blank=True)
    experience=models.CharField(max_length=100)
    info=models.TextField()
    email=models.EmailField()
    map1=models.TextField()
    def __str__(self):
        return self.name

class laws(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    def __str__(self):
        return self.name

class tips(models.Model):
    title=models.CharField(max_length=200)
    image=models.ImageField(upload_to="data",blank=True)
    description=models.TextField()
    def __str__(self):
        return self.title

class alerts(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    infection_mechanism=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    indicator_of_compromise=RichTextField(blank=True,null=True)
    recommendations=models.TextField()
    references=models.TextField()
    def __str__(self):
        return self.name

class security_tips(models.Model):
    title=models.CharField(max_length=200)
    docs=models.FileField(blank=True,null=True)
    def __str__(self):
        return self.title
# Create your models here.

class user_register(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    gen=models.CharField(max_length=20,blank=True,null=True)
    password=models.CharField(max_length=20)
    confirmpassword=models.CharField(max_length=20,blank=True,null=True)
    contact=models.CharField(max_length=10,blank=True,null=True)
    DOB=models.CharField(max_length=10,blank=True,null=True)
    pincode=models.CharField(max_length=6,blank=True,null=True)
    address=models.CharField(max_length=60,blank=True,null=True)  
    image=models.ImageField(upload_to="data",blank=True,null=True)
    def __str__(self):
        return self.name

class myreview(models.Model):
    title=models.CharField(max_length=200)
    detail=models.TextField()
    def __str__(self):
        return self.title

class myhelpandsupport(models.Model):
    issue=models.CharField(max_length=200)
    description=models.TextField()
    def __str__(self):
        return self.issue

class contactus(models.Model):
    message=models.TextField()
    email=models.EmailField()
    name=models.CharField(max_length=20)
    contact=models.CharField(max_length=10,blank=True,null=True)
    def __str__(self):
        return self.message

class ChatMessage(models.Model):
    user=models.CharField(max_length=1000)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.message