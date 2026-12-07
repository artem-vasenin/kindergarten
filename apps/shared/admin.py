from django.contrib import admin

from .models import SiteSettingsModel, SocialModel

class SocialLinksInline(admin.TabularInline):
    model = SocialModel
    extra = 1


@admin.register(SiteSettingsModel)
class SiteSettingsAdmin(admin.ModelAdmin):
    inlines = [SocialLinksInline]

    def has_add_permission(self, request):
        if SiteSettingsModel.objects.exists():
            return False
        return super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False
