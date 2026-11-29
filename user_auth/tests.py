from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase


class AuthenticationTests(APITestCase):
    def test_user_can_register_and_receive_token(self):
        response = self.client.post(
            "/auth/register/",
            {
                "username": "newuser",
                "password": "StrongPassword123!",
                "email": "new@example.com",
            },
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("token", response.data)
        self.assertTrue(
            get_user_model().objects.filter(username="newuser").exists()
        )

    def test_user_can_login_with_valid_credentials(self):
        get_user_model().objects.create_user(
            username="loginuser",
            password="StrongPassword123!",
        )
        response = self.client.post(
            "/auth/login/",
            {
                "username": "loginuser",
                "password": "StrongPassword123!",
            },
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)
