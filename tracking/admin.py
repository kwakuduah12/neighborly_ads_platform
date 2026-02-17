from django.contrib import admin
from .models import Impression, Click

# Register your models here.
@admin.register(Impression)
class ImpressionAdmin(admin.ModelAdmin):
    list_display = ("ad", "created_at")
    list_filter = ("created_at",)
@admin.register(Click)
class ClickAdmin(admin.ModelAdmin):
    list_display = ("ad", "created_at")
    list_filter = ("created_at",)