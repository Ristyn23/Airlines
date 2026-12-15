
from django.db import migrations, models


def move_ticket_prices(apps, schema_editor):
    Flight = apps.get_model('airtickets', 'Flight')
    Ticket = apps.get_model('airtickets', 'Ticket')

    db_alias = schema_editor.connection.alias

    for flight in Flight.objects.using(db_alias).all():
        ticket = Ticket.objects.using(db_alias).filter(
            flight_id=flight.id
        ).order_by('id').first()

        if ticket:
            Flight.objects.using(db_alias).filter(
                id=flight.id
            ).update(price=ticket.price)


class Migration(migrations.Migration):

    dependencies = [
        ('airtickets', '0009_aeroportphoto'),
    ]

    operations = [
        migrations.AddField(
            model_name='flight',
            name='price',
            field=models.DecimalField(
                max_digits=10,
                decimal_places=2,
                default=0
            ),
            preserve_default=False,
        ),
        migrations.RunPython(move_ticket_prices),
        migrations.RemoveField(
            model_name='ticket',
            name='price',
        ),
    ]
