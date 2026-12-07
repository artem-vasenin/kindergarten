from django.db import models

class SiteSettingsModel(models.Model):
    title = models.CharField("Название проекта", max_length=200, blank=True, null=True)
    email = models.EmailField("E-mail", blank=True, null=True)
    phone = models.CharField("Телефон", max_length=12, blank=True, null=True)
    logo = models.ImageField("Логотип", default='default_logo.png', upload_to='site_images', blank=True, null=True)

    class Meta:
        verbose_name = 'Настройки проекта'
        verbose_name_plural = 'Настройки проекта'

    def __str__(self) -> str:
        return "Настройки сайта"


class SocialModel(models.Model):
    title = models.CharField("Наименование", max_length=20)
    url = models.URLField("Ссылка")
    icon_fa = models.CharField("Fa иконка", max_length=20, blank=True, null=True)
    icon_svg = models.TextField("Svg иконка", blank=True, null=True)
    position = models.PositiveIntegerField("Порядок", default=0)

    settings = models.ForeignKey(SiteSettingsModel, on_delete=models.CASCADE, related_name='social_links')

    class Meta:
        ordering = ('position', 'pk')
        verbose_name = 'Соцсеть'
        verbose_name_plural = 'Соцсети'

    def __str__(self) -> str:
        return self.title
