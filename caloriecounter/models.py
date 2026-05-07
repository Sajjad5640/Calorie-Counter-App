from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User (AbstractUser):

    def __str__(self):
        return self.username


#take input Name, Age, Gender, Height, Weight

class UserInfoModel(models.Model):
    GENDER_TYPE = [
        ('Male','Male'),
        ('Female','Female'),
    ]
    user = models.OneToOneField(User,
                                on_delete=models.CASCADE,
                                related_name='user_info',
                                null=True)



    name = models.CharField(max_length=200,null=True)
    age = models.PositiveIntegerField(null=True)
    gender = models.CharField(choices=GENDER_TYPE,max_length=20,null= True)
    height = models.FloatField(null=True)
    weight = models.FloatField(null= True)
    bmr = models.FloatField(null=True)


    def __str__(self):
        return self.name
#take input daily consumed calories (Item name, Calorie consumed)
class ConsumedCalorieModel(models.Model):
    item_name = models.CharField(max_length=200,null=True)
    calorie = models.FloatField(null=True)
    created_at = models.DateTimeField (auto_now_add=True,null=True)
    consumed_by = models.ForeignKey(User,
                                    on_delete=models.CASCADE,
                                    related_name='user_calorie',
                                    null=True)
    def __str__(self):
        return f'{self.name} - {self.user_calorie.username}'


