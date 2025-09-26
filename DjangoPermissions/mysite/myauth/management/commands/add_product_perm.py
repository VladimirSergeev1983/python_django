from django.contrib.auth.models import User, Group, Permission
from django.core.management import BaseCommand


class Command(BaseCommand):
    def handle(self, *args, **options):
        last_id = User.objects.latest('id').id
        user = User.objects.get(pk=last_id)
        permission_add_product = Permission.objects.get(
            codename="add_product",
        )
        user.user_permissions.add(permission_add_product)
        user.save()
