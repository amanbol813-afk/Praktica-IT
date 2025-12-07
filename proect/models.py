from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Certificate(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    issued_at = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    start_date = models.DateField()
    end_date = models.DateField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="students")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Category_r(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Rabota(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    start_date = models.DateField()
    ZP = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="rabota")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"



class StudyRequest(models.Model):
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=30)
    email = models.EmailField()


class JobRequest(models.Model):
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=30)
    email = models.EmailField()
    position = models.CharField(max_length=255)
    salary_expectation = models.CharField(max_length=100)


class ContactInfo(models.Model):
    email = models.EmailField()
    social = models.CharField(max_length=255)
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=255)
    logo = models.ImageField(upload_to="logos/")
