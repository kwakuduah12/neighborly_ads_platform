from django.contrib import admin
from .models import Impression, Click

# Register your models here.

class ImpressionAdmin(admin.ModelAdmin):
    list_display = ("ad", "created_at")
    list_filter = ("created_at",)

class ClickAdmin(admin.ModelAdmin):
    list_display = ("ad", "created_at")
    list_filter = ("created_at")