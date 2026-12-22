from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('airtickets', '0010_flight_price'),
    ]

    operations = [
        migrations.AddField(
            model_name='profile',
            name='totp_key',
            field=models.TextField(
                blank=True,
                null=True,
                verbose_name='TOTP'
            ),
        ),
    ]