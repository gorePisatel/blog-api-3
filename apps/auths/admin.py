from django.contrib.admin import ModelAdmin, register

from apps.auths.models import Group


@register(Group)
class GroupAdmin(ModelAdmin):
    ...