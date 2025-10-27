from django.shortcuts import render,redirect
from django.views import View
from todoApp.forms import RegisterForm,LoginForm,TodoForms,TodoUpdateForm
from todoApp.models import TodoModel
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.views.generic import CreateView,TemplateView,DeleteView,UpdateView,ListView
from django.urls import reverse_lazy
from todoApp.decorators import signin_required
from django.utils.decorators import method_decorator

# Create your views here.
# class UserRegisterView(View):
#     def get(self,request):
#         form=RegisterForm()
#         return render(request,'register.html',{'form':form})
#     def post(self,request):
#         form=RegisterForm(request.POST)
#         if form.is_valid():
#             User.objects.create_user(**form.cleaned_data)   #form.save(),for encrypt,user.object.create_user(),replacing model.object.create_user()
#             messages.success(request,'Registration successful')
#             return  redirect ('login_view')
#         else:+-
#              messages.warning(request,'User already exists')
#              return redirect('register_view')

class UserRegisterView(CreateView):
    form_class=RegisterForm
    model=User
    template_name='register.html'
    
    def form_valid(self, form):
        User.objects.create_user(**form.cleaned_data)
        messages.success(self.request,'Registration successful')
        return  redirect ('login_view')
        
    def form_invalid(self,form):
        messages.warning(self.request,'User already exists')
        return redirect('register_view')
    
class UserLoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,'login.html',{'form':form})
    def post(self,request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            messages.success(request,'Login successful')
            return  redirect ('home_view')
        else:
            messages.warning(request,'Invalid Username or password')
            return  redirect ('login_view')
  #-----------------------------------------------  
# class TodoHomeView(View):
#     def get(self,request):
#         todos=TodoModel.objects.filter(user=request.user)
#         return render(request,'todo_home.html',{'todos':todos})
#------------------------------------------
# class TodoHomeView(TemplateView):
#     template_name="todo_home.html"
    
#     def get_context_data(self, **kwargs):
#         context=super().get_context_data(**kwargs)   #{}
#         todos=TodoModel.objects.filter(user=self.request.user)
#         context['todos']=todos
#         return context
#-------------------------------------------
@method_decorator(signin_required,name='dispatch')    # FOR GET AND POST WORKING
class TodoHomeView(ListView):
    model=TodoModel
    template_name='todo_home.html'
    context_object_name='todos'
    
    
    def get_queryset(self):
        return TodoModel.objects.filter(user=self.request.user)
# class TodoCreateView(View):
#     def get(self,request):
#         form=TodoForms()
#         return render(request,'todo_add.html',{'form':form})  
#     def post(self,request):
#         form=TodoForms(request.POST)
#         print(request.user)
#         if form.is_valid():
#             TodoModel.objects.create(**form.cleaned_data,user=request.user)
#             return redirect('home_view')    

class TodoCreateView(CreateView):
    form_class=TodoForms
    model=TodoModel
    template_name='todo_add.html'
    # success_url=reverse_lazy('home_view')
    def form_valid(self, form):
        TodoModel.objects.create(**form.cleaned_data,user=self.request.user)
        messages.success(self.request,"todo added")
        return redirect('home_view')
    





class UserLogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('login_view')
    
# class TodoDeleteView(View):
#     def get(self,request,*args,**kwargs):

#         todo=TodoModel.objects.get(id=kwargs.get("id"))
#         todo.delete()
#         messages.success(request,'Todo Deleted') 
#         return  redirect ('home_view')

class TodoDeleteView(DeleteView):
    model=TodoModel
    pk_url_kwarg="id"
    template_name='todo_delete.html'
    success_url=reverse_lazy('home_view')
    
# class TodoEditView(View):
#      def get(self,request,*args,**kwargs):
#          todo=TodoModel.objects.get(id=kwargs.get("id"))
#          form=TodoUpdateForm(instance=todo)
#          return render(request,'todo_update.html',{'form':form})
#      def post(self,request,*args,**kwargs):
#          todo=TodoModel.objects.get(id=kwargs.get('id'))
#          form=TodoUpdateForm(request.POST,instance=todo)
#          if form.is_valid():
#              form.save()
#              return  redirect ('home_view')
             
             
class TodoEditView(UpdateView):
    form_class=TodoUpdateForm
    model=TodoModel
    template_name='todo_update.html'
    pk_url_kwarg='id'
    success_url=reverse_lazy('home_view')
        