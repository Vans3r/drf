from django.contrib import admin
from django.contrib.admin import ModelAdmin

from advertisements.models import Advertisement


# Register your models here.
@admin.register(Advertisement)
class Advertisement(admin.ModelAdmin):
    pass