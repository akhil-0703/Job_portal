from django.urls import path
from . import views

urlpatterns = [
    # Logout confirmation
    path('logout/confirm/', views.logout_confirm, name='logout_confirm'),
    path('logout-done/', views.logout_done, name='logout_done'),
    path('signup/', views.signup_view, name='signup'),

    # Employer
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('employer-dashboard/<int:job_id>/applications/', views.job_applications, name='job_applications'),
    path('post-job/', views.post_job, name='post_job'),

    # Job listings
    path('', views.job_list, name='job_list'),
    path('job/<int:job_id>/', views.job_detail, name='job_detail'),

    # Apply for job
    path('job/<int:job_id>/apply/', views.apply_for_job, name='apply_for_job'),
    path('applications/', views.my_applications, name='my_applications'),

]



