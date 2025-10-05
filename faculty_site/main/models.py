from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=255)
    head = models.CharField(max_length=255)
    color = models.CharField(max_length=7, default="#ffffff")

    def __str__(self):
        return self.name


class Program(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=10)
    description = models.TextField()
    coordinator_name = models.CharField(max_length=255)
    coordinator_contact = models.CharField(max_length=255)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='programs')
    subjects = models.TextField()
    color = models.CharField(max_length=7, default="#ffffff")  

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='teachers')

    def __str__(self):
        return self.name

class MainPageContent(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()

    def __str__(self):
        return self.title
