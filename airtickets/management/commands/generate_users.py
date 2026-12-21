
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from airtickets.models import Profile
from faker import Faker


class Command(BaseCommand):
    help = "Генерация клиентов"

    def handle(self, *args, **options):
        fake = Faker(["ru_RU"])

        count = max(
            0,
            1000 - User.objects.filter(
                profile__role=Profile.Role.client
            ).count()
        )

        start = User.objects.count()
        users = []

        for index in range(count):
            users.append(User(
                username=f"client_{start + index}",
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                email=fake.email(),
                password=make_password("test12345"),
                is_active=True
            ))

        created_users = User.objects.bulk_create(
            users,
            batch_size=500
        )

        profiles = []

        for user in created_users:
            profiles.append(Profile(
                user=user,
                role=Profile.Role.client
            ))

        Profile.objects.bulk_create(profiles, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(
                f"Создано клиентов: {count}"
            )
        )
