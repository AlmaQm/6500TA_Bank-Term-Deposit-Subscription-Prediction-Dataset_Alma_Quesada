from django.contrib import admin
from .models import ProfileUser, Job, Marital, Education, Poutcome, Client

# Register your models here.

admin.site.register(ProfileUser)
admin.site.register(Job)
admin.site.register(Marital)
admin.site.register(Education)
admin.site.register(Poutcome)
admin.site.register(Client)