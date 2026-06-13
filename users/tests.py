from django.test import TestCase

from users.models import User


class UserModelTests(TestCase):
    def test_default_role_is_advertiser(self):
        user = User.objects.create_user(username="advertiser1", password="test-pass")
        self.assertEqual(user.role, User.Role.ADVERTISER)

    def test_str_includes_username_and_role(self):
        user = User.objects.create_user(
            username="admin1",
            password="test-pass",
            role=User.Role.ADMIN,
        )
        self.assertEqual(str(user), "admin1 (ADMIN)")
