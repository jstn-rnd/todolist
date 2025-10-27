from django import forms
from .models import Todo

class TaskForm(forms.ModelForm):
  class Meta:
    model = Todo
    fields = '__all__'
    labels = {
      'task_id': 'Task ID',
      'title': 'Title',
      'description': 'Description',
      'deadline': 'Deadline',
      'priority': 'Priority',
      'completed': 'Completed'
    }

    widgets = {
      'title': forms.TextInput(
        attrs={'placeholder': '...', 'class': 'form-control'}),
      'description': forms.TextInput(
        attrs={'placeholder': '...', 'class': 'form-control'}),
      'deadline': forms.DateInput(
        attrs={'placeholder': '...', 'class': 'form-control', 'type': 'date'}),
      'priority': forms.Select(
        choices=[
          (1, 'Low'),
          (2, 'Medium'),
          (3, 'High'),
        ],
        attrs={'class': 'form-select'}),
      # 'completed': forms.CheckboxInput(
      #   attrs={'class': 'form-check'}),
    }
