from django.core.management.base import BaseCommand
from users.models import Role


class Command(BaseCommand):
    help = 'Создаёт начальные роли'

    def handle(self, *args, **kwargs):
        roles = [
            (Role.ADMIN, 'Администратор системы'),
            (Role.MANAGER, 'Менеджер'),
            (Role.VIEWER, 'Только просмотр'),
        ]
        for name, description in roles:
            role, created = Role.objects.get_or_create(name=name, defaults={'description': description})
            if created:
                self.stdout.write(f'Создана роль: {name}')
            else:
                self.stdout.write(f'Роль уже существует: {name}')
