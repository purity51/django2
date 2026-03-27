from django.urls import path
from mayapp import views

urlpatterns=[
path('',views.index,name='my_index')
]