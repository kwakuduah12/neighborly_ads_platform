from ipaddress import ip_address
from django.db import models
from django.db.models import indexes
from campaigns.models import AdCreative

# Create your models here.
class Impression(models.Model):
    ad = models.ForeignKey(
        AdCreative, 
        on_delete=models.CASCADE,
        related_name="impressions"
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["created_at"]),
        ]
    
    def __str__(self):
        return f"Impression for {self.ad.title} at {self.created_at}"

class Click(models.Model):
    ad = models.ForeignKey(
        AdCreative, 
        on_delete=models.CASCADE,
        related_name="clicks"
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["created_at"]),
        ]
    
    def __str__(self):
        return f"Impression for {self.ad.title} at {self.created_at}"

