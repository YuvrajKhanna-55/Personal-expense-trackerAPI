from decimal import Decimal

from django.db.models import Sum
from django.db.models.functions import TruncMonth
from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, SavingsGoal, Transaction
from .serializers import (
    CategorySerializer,
    SavingsGoalSerializer,
    TransactionSerializer,
)


class IsOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class OwnedViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CategoryViewSet(OwnedViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TransactionViewSet(OwnedViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        transaction_type = self.request.query_params.get("type")
        category = self.request.query_params.get("category")
        start_date = self.request.query_params.get("start_date")
        end_date = self.request.query_params.get("end_date")
        search = self.request.query_params.get("search")

        if transaction_type:
            queryset = queryset.filter(type=transaction_type)
        if category:
            queryset = queryset.filter(category_id=category)
        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        if end_date:
            queryset = queryset.filter(date__lte=end_date)
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset

    @action(detail=False, methods=["get"])
    def summary(self, request):
        income = (
            self.get_queryset()
            .filter(type=Transaction.Type.INCOME)
            .aggregate(total=Sum("amount"))["total"]
            or Decimal("0")
        )
        expenses = (
            self.get_queryset()
            .filter(type=Transaction.Type.EXPENSE)
            .aggregate(total=Sum("amount"))["total"]
            or Decimal("0")
        )
        return Response(
            {
                "total_income": income,
                "total_expenses": expenses,
                "available_savings": income - expenses,
            }
        )

    @action(detail=False, methods=["get"])
    def monthly(self, request):
        rows = (
            self.get_queryset()
            .annotate(month=TruncMonth("date"))
            .values("month", "type")
            .annotate(total=Sum("amount"))
            .order_by("-month")
        )
        return Response(rows)


class SavingsGoalViewSet(OwnedViewSet):
    queryset = SavingsGoal.objects.all()
    serializer_class = SavingsGoalSerializer