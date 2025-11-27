from django.shortcuts import redirect,render
from django.contrib.auth.models import User
from django.shortcuts import HttpResponse
from django.contrib.auth import authenticate,login,logout
 

 
from .models import Doctors
from .models import  Patient
from .models import Stafff
 

 
 


# Create your views here.
def home(request):
    return render(request, 'doctors/home.html')

def doctors(request):
    doc = Doctors.objects.all()

    context = {

        'doc': doc,

    }
    return render(request, 'doctors/doctors.html', context)

 
 

def add(request):
    if request.method == "POST":
        Name = request.POST.get('Name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        

        # Create and save the new doctor record
        doc = Doctors(
            Name=Name,
            email=email,
            address=address,
            phone=phone
        )
        doc.save()
        
        return redirect('doctors')
    return render(request, 'doctors/doctors.html')


def edit(request):
    doc = Doctors.objects.all()

    context = {
        'doc':doc,

    }
    return redirect(request, 'doctors/doctors.html',context)



def update(request,id):
     if request.method == "POST":
         Name = request.POST.get('Name')
         email =request.POST.get('email')
         address =request.POST.get('address')
         phone = request.POST.get('phone')

         doc = Doctors(
             id = id ,
             Name = Name,
             email = email,
             address = address,
             phone = phone,

         )
         doc.save()
         return redirect('doctors')

     
     
     return redirect(request, 'doctors/doctors.html')


def delete(request,id):
      doc = Doctors.objects.filter(id = id)
      doc.delete()
      
    
      context = {
          'doc': doc,
      }


      return redirect('doctors')




#view patients

def pati(request):
    patt = Patient.objects.all()
    context = {
        'patt': patt,

    }
    return render(request, 'doctors/pati.html',context)

def addp(request):
    if request.method == "POST":
         name = request.POST.get('name')
         age = request.POST.get('age') 
         address = request.POST.get('address')
         phone = request.POST.get('phone')  

         patt = Patient (
             name = name,
             age = age,
             address = address,
             phone = phone
         )    
         patt.save()
         return redirect('pati')  
    
    return render(request, 'doctors/pati.html')

def editp(request):
    patt = Patient.objects.all()

    context = {
        'patt': patt,
    }
    return redirect(request,'pati.html',context)

def updatep(request,id):
 if request.method == "POST":
     name = request.POST.get('name')
     age = request.POST.get('age')
     address = request.POST.get('address')
     phone= request.POST.get('phone')

     patt = Patient(
         id = id,
         name =name,
         age = age,
         address = address,
         phone = phone,

     )
     patt.save()
     return redirect('pati')

 return redirect(request,'pati.html')

def deletep (request,id):
     patt = Patient.objects.filter(id = id)
     patt.delete()

     context = {
         'patt': patt,

     }
     return redirect('pati')







def staff(request):
    st = Stafff.objects.all()

    context = {

        'st':st,
    }
    return render(request, 'doctors/staff.html',context)

def adds(request):
    if request.method == "POST":
         name = request.POST.get('name')
         shift = request.POST.get('shift') 
         address = request.POST.get('address')
         phone = request.POST.get('phone')  

         st = Stafff (
             name = name,
             shift = shift,
             address = address,
             phone = phone
         )    
         st.save()
         return redirect('staff')  
    
    return render(request, 'doctors/staff.html')

def edits(request):
    st = Stafff.objects.all()

    context = {
        'st': st,
    }
    return redirect(request,'staff.html',context)

def updates(request,id):
 if request.method == "POST":
     name = request.POST.get('name')
     shift = request.POST.get('shift')
     address = request.POST.get('address')
     phone= request.POST.get('phone')

     st= Stafff(
         id = id,
         name =name,
         shift = shift,
         address = address,
         phone = phone,

     )
     st.save()
     return redirect('staff')

 return redirect(request,'staff.html')


def deletes (request,id):
     st = Stafff.objects.filter(id = id)
     st.delete()

     context = {
         'st': st,

     }
     return redirect('staff')







def signup(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        email=request.POST.get('email')
        pass1=request.POST.get('password1')
        pass2=request.POST.get('password2')


        if pass1!=pass2:
            return HttpResponse("your two pass is not same")
        else:
          my_user=User.objects.create_user(uname,email,pass1)
          my_user.save()
          return redirect('login')


    return render(request, 'doctors/signup.html')







def login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        pass1=request.POST.get('pass')
        user=authenticate(request,username=username,password=pass1)
        if user is not None:
        
            return redirect('home')
        else:
            return HttpResponse("Username or password is incorrect")
        
    return render(request, 'doctors/login.html')



def logout(request):
    
    return redirect('login')





 



 


 








 


 





 




 
    

 


 


     
    



 
    






 
 

 


 

 
 
      




























     


