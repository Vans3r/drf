from django.contrib.auth.models import User
from rest_framework import serializers

from advertisements.models import Advertisement
from rest_framework.exceptions import ValidationError

from advertisements.models import AdvertisementStatusChoices


class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name',
                  'last_name',)


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""

    creator = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator',
                  'status', 'created_at', )

    def create(self, validated_data):
        """Метод для создания"""

        # Простановка значения поля создатель по-умолчанию.
        # Текущий пользователь является создателем объявления
        # изменить или переопределить его через API нельзя.
        # обратите внимание на `context` – он выставляется автоматически
        # через методы ViewSet.
        # само поле при этом объявляется как `read_only=True`
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """Метод для валидации данных."""
        user = self.context["request"].user
        if self.instance is None:
            open_ads_count = Advertisement.objects.filter(
                creator=user,
                status=AdvertisementStatusChoices.OPEN
            ).count()
            if open_ads_count >= 10:
                raise ValidationError({
                    'status': 'У пользователя уже 10 открытых объявлений'
                })
        else:
            if data.get('status') == AdvertisementStatusChoices.OPEN:
                open_ads_count = Advertisement.objects.filter(
                    creator=user,
                    status=AdvertisementStatusChoices.OPEN
                ).exclude(id=self.instance.id).count()
                if open_ads_count >= 10:
                    raise ValidationError({
                        'status': 'У пользователя уже 10 открытых объявлений'
                    })
        return data
