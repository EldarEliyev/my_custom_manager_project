from django.db import models


class TaskManager(models.Manager):
    def completed(self):
        return self.filter(is_completed=True)
    
    def search(self, query):
        return self.filter(title__icontains=query)

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    is_completed = models.BooleanField(default=True)

    objects = TaskManager()

    def __str__(self):
        return self.title
    

    