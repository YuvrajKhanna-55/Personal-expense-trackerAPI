from decimal import Decimal

from rest_framework import serializers

from .models import Category, SavingsGoal, Transaction


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "type"]
        read_only_fields = ["id"]


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = [
            "id",
            "category",
            "title",
            "amount",
            "type",
            "date",
            "description",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_amount(self, value):
        if value <= Decimal("0"):
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value

    def validate(self, attrs):
        category = attrs.get("category", getattr(self.instance, "category", None))
        transaction_type = attrs.get("type", getattr(self.instance, "type", None))
        request = self.context["request"]

        if category.user_id != request.user.id:
            raise serializers.ValidationError(
                {"category": "You can only use your own categories."}
            )
        if category.type != transaction_type:
            raise serializers.ValidationError(
                {"category": "Category type must match transaction type."}
            )
        return attrs


class SavingsGoalSerializer(serializers.ModelSerializer):
    remaining_amount = serializers.SerializerMethodField()
    progress_percentage = serializers.SerializerMethodField()

    class Meta:
        model = SavingsGoal
        fields = [
            "id",
            "name",
            "target_amount",
            "saved_amount",
            "remaining_amount",
            "progress_percentage",
            "deadline",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "remaining_amount",
            "progress_percentage",
            "created_at",
            "updated_at",
        ]

    def validate_target_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Target amount must be greater than zero.")
        return value

    def validate_saved_amount(self, value):
        if value < 0:
            raise serializers.ValidationError("Saved amount cannot be negative.")
        return value

    def get_remaining_amount(self, obj):
        return max(obj.target_amount - obj.saved_amount, Decimal("0"))

    def get_progress_percentage(self, obj):
        if obj.target_amount == 0:
            return Decimal("0")
        return min(
            (obj.saved_amount / obj.target_amount) * Decimal("100"),
            Decimal("100"),
        ).quantize(Decimal("0.01"))