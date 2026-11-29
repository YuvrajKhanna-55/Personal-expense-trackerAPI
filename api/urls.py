from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, SavingsGoalViewSet, TransactionViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("transactions", TransactionViewSet, basename="transaction")
router.register("savings", SavingsGoalViewSet, basename="savings")

urlpatterns = [
    path("", include(router.urls)),
]