from .models import SiteSettingsModel


def site_settings(request):
    settings = SiteSettingsModel.objects.prefetch_related('social_links').first()
    return {'site_settings': settings}