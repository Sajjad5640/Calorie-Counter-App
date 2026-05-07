from django.urls import path
from caloriecounter.views import *


urlpatterns = [
    path ('',register_page,name='register'),
    path ('login-page/',login_page,name='login'),
    path ('dashboard-page/',dashboard_page,name='dashboard'),
    path ('logout/',logout_page,name='logout'),
    path ('dashboard/',dashboard_page, name = 'dashboard'),
    path ('profile/',profile_page, name = 'profile'),
    path ('update-profile/',update_profile, name = 'update_profile'),
    path ('consume-calorie-list/',calorie_consume_list, name = 'calorie_consume_list'),
    path ('add-consume-calorie/',add_consumed_calorie, name = 'add_consumed_calorie'),
    path ('update-consume-calorie/<int:id>/',update_consumed_calorie, name = 'update_consumed_calorie'),
    path ('delete-consume-calorie/<int:id>/',delete_consumed_calorie, name = 'delete_consumed_calorie'),
]