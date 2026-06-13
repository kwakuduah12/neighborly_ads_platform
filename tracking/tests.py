from datetime import date
from decimal import Decimal

from django.test import TestCase

from campaigns.models import AdCreative, Campaign
from tracking.models import Click, Impression
from users.models import User


class TrackingModelTests(TestCase):
    def setUp(self):
        advertiser = User.objects.create_user(username="advertiser1", password="test-pass")
        campaign = Campaign.objects.create(
            advertiser=advertiser,
            name="Spring Sale",
            daily_budget=Decimal("10.00"),
            total_budget=Decimal("100.00"),
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 31),
        )
        self.ad = AdCreative.objects.create(
            campaign=campaign,
            title="50% Off",
            image_url="https://example.com/ad.png",
            destination_url="https://example.com/shop",
        )

    def test_impression_str(self):
        impression = Impression.objects.create(ad=self.ad, ip_address="127.0.0.1")
        self.assertIn("Impression for 50% Off", str(impression))

    def test_click_str(self):
        click = Click.objects.create(ad=self.ad, ip_address="127.0.0.1")
        self.assertIn("Click for 50% Off", str(click))
