from django import forms
from django.contrib.auth.models import User
from todoApp.models import TodoModel

class RegisterForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email','password']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control' ,'placeholder':'Username'}),
            'email':forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Email'}),
            'password':forms.PasswordInput(attrs={'class':'form-control' , 'placeholder':'password'}),
        }
        
class LoginForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control' ,'placeholder':'Username'}),
            'password':forms.PasswordInput(attrs={'class':'form-control' , 'placeholder':'password'}),
        
    }
class TodoForms(forms.ModelForm):
    class Meta:
        model=TodoModel
        fields=['title','description','due_date']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control' }),
            'description':forms.Textarea(attrs={'class':'form-control'}),
            'due_date':forms.DateInput(attrs={'class':'form-control','type':'date' }),
        }                
class TodoUpdateForm(forms.ModelForm):
    
    class Meta:
        model =TodoModel
        fields = ['title','description','due_date','status']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'description':forms.Textarea(attrs={'class':'form-control'}),
           'due_date':forms.DateInput(attrs={'class':'form-control','type':'date'}),

            'status':forms.Select(attrs={'class':'form-select'}),
        }        