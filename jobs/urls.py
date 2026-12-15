from django.urls import path
from . import views
urlpatterns=[
 path('',views.home,name='home'),
 path('jobs/',views.job_list,name='job-list'),
 path('jobs/add/',views.job_create,name='job-create'),
 path('jobs/<int:pk>/',views.job_detail,name='job-detail'),
 path('jobs/<int:pk>/edit/',views.job_update,name='job-update'),
 path('jobs/<int:pk>/delete/',views.job_delete,name='job-delete'),
]
