
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from faker import Faker
from tqdm import tqdm
from transliterate import translit
import re

from airtickets.models import Profile


class Command(BaseCommand):
    def handle(self, *args, **options):
        fake = Faker(['ru_RU'])

        for index in tqdm(list(range(1000))):
            fio = fake.name()
            fio_translited = translit(fio, 'ru', reversed=True).lower()
            fio_translited = re.sub("['-]", '', fio_translited)
            fio_translited = fio_translited.replace(' ', '_')

            username = f'client_{fio_translited}_{index}'

            user = User.objects.create_user(
                username=username,
                email=f'{username}@yandex.ru',
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                password='123'
            )

            user.profile.role = Profile.Role.client
            user.profile.save()
