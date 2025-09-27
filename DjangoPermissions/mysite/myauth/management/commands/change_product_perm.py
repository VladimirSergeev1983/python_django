from django.contrib.auth.models import User, Group, Permission
from django.core.management import BaseCommand


class Command(BaseCommand):
    def handle(self, *args, **options):
        last_id = User.objects.latest('id').id
        user = User.objects.get(pk=last_id)
        permission_change_product = Permission.objects.get(
            codename="change_product",
        )
        user.user_permissions.add(permission_change_product)
        user.save()
