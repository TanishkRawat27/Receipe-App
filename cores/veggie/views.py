from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages

# Create your views here.
def receipe(request):
    if request.method == 'POST':
      data = request.POST
      receipe_name = data.get('receipe_name')
      receipe_description = data.get('receipe_description')
      receipe_image = request.FILES.get('receipe_image')

      Receipe.objects.create(
         receipe_name = receipe_name,
         receipe_description = receipe_description,
         receipe_image = receipe_image, 
      )

    
    return render(request,'receipe.html')

def view(request):
   queryset = Receipe.objects.all()


   if request.GET.get('search'):
      queryset = queryset.filter(receipe_name__icontains = request.GET.get('search'))

   context = {'receipe':queryset}
   return render(request,'view.html',context)

def delete(request,id):
   de = Receipe.objects.get(id=id)
   de.delete()
   return redirect('view')

def update(request,id):
   query = Receipe.objects.get(id = id)
   cont = {'receipe':query}


   if request.method == 'POST':
      data = request.POST
      receipe_name = data.get('receipe_name')
      receipe_description = data.get('receipe_description')
      receipe_image = request.FILES.get('receipe_image')

      query.receipe_name = receipe_name
      query.receipe_description = receipe_description

      if receipe_image:
         query.receipe_image = receipe_image

         query.save()  
         return redirect('view') 

   return render(request,'update.html',cont)

def register(request):
   if request.method == 'POST':
      first_name = request.POST.get('first_name')
      last_name = request.POST.get('last_name')
      username = request.POST.get('username')
      password = request.POST.get('password')

      user = User.objects.filter(username=username)
      if user.exists():
         messages.info(request,'Username already exist')
         return redirect('receipe')

      user = User.objects.create(
         first_name = first_name,
         last_name = last_name,
         username = username,
      )
      user.set_password(password)
      user.save()
      messages.info(request,'Account created sucessfully')
      return redirect('register')


   return render(request,'register.html')