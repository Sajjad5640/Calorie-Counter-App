from django.contrib import admin
from caloriecounter.models import User,UserInfoModel,ConsumedCalorieModel
# Register your models here.
admin.site.register([User,
                     UserInfoModel,
                     ConsumedCalorieModel])


