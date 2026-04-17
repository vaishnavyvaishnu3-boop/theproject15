from django.urls import path
from. views import student_create,student_update,student_delete,student_list


urlpatterns = [
    path('create/',student_create,name='student_create'),
    path('update/<int:id>/',student_update,name='student_update'),
    path('delete/<int:id>/',student_delete,name='student_delete'),
    path('list/',student_list,name='student_list'),



]