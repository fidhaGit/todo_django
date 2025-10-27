from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class TodoModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    description=models.TextField(max_length=100)
    due_date=models.DateField() 
    created_date=models.DateField(auto_now_add=True)
    options=(
        ("pending",'pending'),
        ("completed","completed",)
    )
    status=models.CharField(max_length=100,default="pending",choices=options)