from django.db import models

# Create your models here.
class Doctors(models.Model):
    
    Name= models.CharField(max_length=200)
    email= models.EmailField(max_length=100)
    address= models.TextField()
    phone=  models.IntegerField()

    def __str__(self) :
        return self.name
    

    #patient model

class Patient(models.Model):
    
    name= models.CharField(max_length=200)
    age= models.CharField(max_length=100)
    address= models.TextField()
    phone=  models.IntegerField()

    def __str__(self) :
        return self.name
    


class Stafff(models.Model):
    
    name= models.CharField(max_length=200)
    shift= models.TextField()
    address= models.TextField()
    phone=  models.IntegerField()

    def __str__(self) :
        return self.name
    




 
   


 
 
 

 
   

     
