from django_filters import rest_framework as filters, DateFromToRangeFilter

from advertisements.models import Advertisement

from advertisements.models import AdvertisementStatusChoices


class AdvertisementFilter(filters.FilterSet):
    """Фильтры для объявлений."""
    created_at = DateFromToRangeFilter()
    status = filters.ChoiceFilter(choices=AdvertisementStatusChoices)
    # TODO: задайте требуемые фильтры

    class Meta:
        model = Advertisement
        fields = ['status','created_at']