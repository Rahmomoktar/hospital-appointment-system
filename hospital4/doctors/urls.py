from django.urls import path
 
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.doctors, name='doctors'),
    path('add/', views.add, name='add'),
    path('edit/', views.edit, name='edit'),
    path('update/<str:id>', views.update,name='update'),
    path('delete/<str:id>', views.delete, name='delete'),
    path('pati/', views.pati, name='pati'),
    path('addp/', views.addp,name='addp'),
    path('editp/', views.editp,name='editp'),
    path('updatep/<str:id>',views.updatep,name='updatep'),
    path('deletep/<str:id>', views.deletep, name='deletep'),
    path('staff/', views.staff, name='staff'),
    path('adds/', views.adds,name='adds'),
    path('edits/', views.edits,name='edits'),
    path('updates/<str:id>',views.updates,name='updates'),
    path('deletes/<str:id>', views.deletes, name='deletes'),
    path('signup/',views.signup, name='signup'),
    path('login/',views.login, name='login'),
 
    path('logout/', views.logout, name='logout'),


  

   
 

   
   
 
  
 



 

 
 
 


     

   




    


 




 
 
    
   

 
]
