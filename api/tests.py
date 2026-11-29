from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Category, SavingsGoal, Transaction


class ExpenseTrackerTests(APITestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="owner",
            password="StrongPassword123!",
        )
        self.other_user = user_model.objects.create_user(
            username="other",
            password="StrongPassword123!",
        )
        token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

        self.category = Category.objects.create(
            user=self.user,
            name="Food",
            type=Category.Type.EXPENSE,
        )
        self.other_category = Category.objects.create(
            user=self.other_user,
            name="Travel",
            type=Category.Type.EXPENSE,
        )

    def test_user_can_create_and_read_own_transaction(self):
        response = self.client.post(
            "/transactions/",
            {
                "category": self.category.id,
                "title": "Lunch",
                "amount": "250.00",
                "type": "expense",
                "date": "2026-11-23",
            },
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        response = self.client.get("/transactions/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_user_cannot_use_another_users_category(self):
        response = self.client.post(
            "/transactions/",
            {
                "category": self.other_category.id,
                "title": "Unauthorized",
                "amount": "100.00",
                "type": "expense",
                "date": "2026-11-23",
            },
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_cannot_read_another_users_transaction(self):
        transaction = Transaction.objects.create(
            user=self.other_user,
            category=self.other_category,
            title="Private",
            amount="500.00",
            type=Transaction.Type.EXPENSE,
            date="2026-11-23",
        )

        response = self.client.get(f"/transactions/{transaction.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_can_delete_only_own_savings_goal(self):
        own_goal = SavingsGoal.objects.create(
            user=self.user,
            name="Laptop",
            target_amount="60000.00",
        )
        other_goal = SavingsGoal.objects.create(
            user=self.other_user,
            name="Camera",
            target_amount="50000.00",
        )

        response = self.client.delete(f"/savings/{own_goal.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        response = self.client.delete(f"/savings/{other_goal.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
