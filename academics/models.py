from django.db import models


class Class(models.Model):
    name = models.CharField(max_length=50)  # e.g 10th
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Section(models.Model):
    name = models.CharField(max_length=10)  # A, B, C
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='sections')

    def __str__(self):
        return f"{self.class_obj.name} - {self.name}"


class Subject(models.Model):
    name = models.CharField(max_length=100)
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='subjects')

    def __str__(self):
        return self.name