from django.contrib import admin
from .models import AdCreative, Campaign


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ("name", "advertiser", "status", "daily_budget", "total_budget")
    list_filter = ("status",)
    search_fields = ("name",)

@admin.register(AdCreative)
class AdCreativeAdmin(admin.ModelAdmin):
    list_display = ("title", "campaign", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", )
