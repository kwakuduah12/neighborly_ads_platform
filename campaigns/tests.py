from datetime import date
from decimal import Decimal

from django.test import TestCase

from campaigns.models import AdCreative, Campaign
from users.models import User


class CampaignModelTests(TestCase):
    def setUp(self):
        self.advertiser = User.objects.create_user(
            username="advertiser1",
            password="test-pass",
        )

    def test_default_status_is_draft(self):
        campaign = Campaign.objects.create(
            advertiser=self.advertiser,
            name="Spring Sale",
            daily_budget=Decimal("10.00"),
            total_budget=Decimal("100.00"),
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 31),
        )
        self.assertEqual(campaign.status, Campaign.Status.DRAFT)

    def test_str_includes_name_and_status(self):
        campaign = Campaign.objects.create(
            advertiser=self.advertiser,
            name="Spring Sale",
            daily_budget=Decimal("10.00"),
            total_budget=Decimal("100.00"),
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 31),
            status=Campaign.Status.ACTIVE,
        )
        self.assertEqual(str(campaign), "Spring Sale (ACTIVE)")


class AdCreativeModelTests(TestCase):
    def setUp(self):
        self.advertiser = User.objects.create_user(
            username="advertiser1",
            password="test-pass",
        )
        self.campaign = Campaign.objects.create(
            advertiser=self.advertiser,
            name="Spring Sale",
            daily_budget=Decimal("10.00"),
            total_budget=Decimal("100.00"),
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 31),
        )

    def test_str_includes_title_and_campaign_name(self):
        ad = AdCreative.objects.create(
            campaign=self.campaign,
            title="50% Off",
            image_url="https://example.com/ad.png",
            destination_url="https://example.com/shop",
        )
        self.assertEqual(str(ad), "50% Off - Spring Sale")
