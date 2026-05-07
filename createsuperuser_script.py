import os
import django

# Django এনভায়রনমেন্ট সেটআপ
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calorieapp.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# তোমার পছন্দের ইউজারনেম, ইমেইল এবং পাসওয়ার্ড এখানে দাও
username = 'admin'
email = 'admin@gmail.com'
password = '12345'

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Superuser '{username}' created successfully!")
else:
    print(f"Superuser '{username}' already exists.")