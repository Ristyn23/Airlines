from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User


class Profile(models.Model):
    class Role(models.IntegerChoices):
        undefined = 0
        admin = 1
        client = 2

    user = models.OneToOneField(
        "auth.User",
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    role = models.IntegerField(
        "Роль",
        choices=Role,
        default=Role.undefined
    )
    totp_key = models.TextField(
        "TOTP",
        null=True,
        blank=True
    )

    def __str__(self):
        return self.user.username if self.user else f"Profile {self.id}"


@receiver(post_save, sender=User)
def on_user_create(sender, instance, created, *args, **kwargs):
    if created:
        Profile.objects.create(
            user=instance,
            role=Profile.Role.undefined
        )


# Create your models here.
class Aeroport(models.Model):
    name = models.TextField()
    city = models.TextField()
    country = models.TextField()
    iata_code = models.TextField()
    image = models.ImageField(
        "Картинка",
        null=True,
        upload_to='aeroports'
    )


class AeroportPhoto(models.Model):
    aeroport = models.ForeignKey(
        "airtickets.Aeroport",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="images"
    )
    image = models.ImageField(
        "Картинка",
        null=True,
        upload_to="aeroport_image"
    )

    class Meta:
        verbose_name = "Фото альбома"
        verbose_name_plural = "Фото альбома"


class Flight(models.Model):
    number = models.TextField()
    depature_date = models.DateField()
    depature_time = models.TimeField()
    arrival_date = models.DateField()
    arrival_time = models.TimeField()
    depature_aeroport = models.ForeignKey(
        "airtickets.Aeroport",
        on_delete=models.CASCADE,
        null=True,
        related_name='departure_flights'
    )
    arrival_aeroport = models.ForeignKey(
        "airtickets.Aeroport",
        on_delete=models.CASCADE,
        null=True,
        related_name='arrival_flights'
    )
    plane = models.ForeignKey(
        "airtickets.Plane",
        on_delete=models.CASCADE,
        null=True
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


class Plane(models.Model):
    model = models.TextField()
    board_number = models.TextField()
    image = models.ImageField(
        "Картинка",
        null=True,
        upload_to='planes'
    )


class Seat(models.Model):
    plane = models.ForeignKey(
        "airtickets.Plane",
        on_delete=models.CASCADE
    )
    row_number = models.IntegerField()
    seat_letter = models.TextField()


class Ticket(models.Model):
    client = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
        null=True
    )
    flight = models.ForeignKey(
        "airtickets.Flight",
        on_delete=models.CASCADE,
        null=True
    )
    seat = models.ForeignKey(
        "airtickets.Seat",
        on_delete=models.CASCADE,
        null=True
    )
    purchase_date = models.DateField(auto_now_add=True)