from django.db import models

# Create your models here.

class Todo(models.Model):
  task_id = models.AutoField(primary_key='true')
  title = models.CharField(max_length=100)
  description = models.TextField()
  deadline = models.DateTimeField()
  PRIORITY_CHOICES = [
    (1, 'Low'),
    (2, 'Medium'),
    (3, 'High'),
  ]
  priority = models.IntegerField(default=2, choices=PRIORITY_CHOICES)
  progress = models.BooleanField(default=False)

    
  def __str__ (self):
    return self.title

