from django.test import TestCase
from model_bakery import baker

from rest_framework.test import APIClient

from django.contrib.auth.models import User
from airtickets.models import Aeroport, Flight, Plane, Seat, Ticket


class AeroportViewsetTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_get_list(self):
        aeroport = baker.make("Aeroport")

        r = self.client.get('/api/aeroports/')
        data = r.json()['results']

        assert aeroport.name == data[0]['name']
        assert aeroport.id == data[0]['id']
        assert len(data) == 1

    def test_create_aeroport(self):
        r = self.client.post('/api/aeroports/', {
            'name': 'Аэропорт',
            'city': 'Рига',
            'country': 'Латвия',
            'iata_code': 'RIX',
        })

        new_aeroport_id = r.json()['id']

        aeroport = Aeroport.objects.filter(id=new_aeroport_id).first()

        assert len(Aeroport.objects.all()) == 1
        assert aeroport.name == 'Аэропорт'
        assert aeroport.city == 'Рига'
        assert aeroport.country == 'Латвия'
        assert aeroport.iata_code == 'RIX'

    def test_delete_aeroport(self):
        aeroport = baker.make("Aeroport", _quantity=10)

        r = self.client.get('/api/aeroports/')
        data = r.json()['results']

        assert len(data) == 10

        aeroport_id_to_delete = aeroport[3].id

        self.client.delete(f'/api/aeroports/{aeroport_id_to_delete}/')

        r = self.client.get('/api/aeroports/')
        data = r.json()['results']

        assert len(data) == 9
        assert aeroport_id_to_delete not in [i['id'] for i in data]

    def test_update_aeroport(self):
        aeroport = baker.make("Aeroport")

        r = self.client.get(f'/api/aeroports/{aeroport.id}/')
        data = r.json()

        assert data['name'] == aeroport.name

        r = self.client.put(f'/api/aeroports/{aeroport.id}/', {
            'name': 'Новый аэропорт',
            'city': 'Москва',
            'country': 'Россия',
            'iata_code': 'SVO',
        }, content_type='application/json')

        assert r.status_code == 200

        r = self.client.get(f'/api/aeroports/{aeroport.id}/')
        data = r.json()

        assert data['name'] == 'Новый аэропорт'
        assert data['city'] == 'Москва'
        assert data['country'] == 'Россия'
        assert data['iata_code'] == 'SVO'

        aeroport.refresh_from_db()

        assert aeroport.name == 'Новый аэропорт'


class PlaneViewsetTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_get_list(self):
        plane = baker.make("Plane")

        r = self.client.get('/api/planes/')
        data = r.json()['results']

        assert plane.id == data[0]['id']
        assert plane.model == data[0]['model']
        assert len(data) == 1

    def test_create_plane(self):
        r = self.client.post('/api/planes/', {
            'model': 'Boeing 737',
            'board_number': 'RA-73001',
        })

        new_plane_id = r.json()['id']
        plane = Plane.objects.filter(id=new_plane_id).first()

        assert r.status_code == 201
        assert Plane.objects.count() == 1
        assert plane.model == 'Boeing 737'
        assert plane.board_number == 'RA-73001'

    def test_delete_plane(self):
        planes = baker.make("Plane", _quantity=10)

        r = self.client.get('/api/planes/')
        assert len(r.json()['results']) == 10

        plane_id_to_delete = planes[3].id
        self.client.delete(f'/api/planes/{plane_id_to_delete}/')

        r = self.client.get('/api/planes/')
        data = r.json()['results']

        assert len(data) == 9
        assert plane_id_to_delete not in [i['id'] for i in data]

    def test_update_plane(self):
        plane = baker.make("Plane")

        r = self.client.put(f'/api/planes/{plane.id}/', {
            'model': 'Airbus A320',
            'board_number': 'RA-32001',
        }, content_type='application/json')

        assert r.status_code == 200

        plane.refresh_from_db()
        assert plane.model == 'Airbus A320'
        assert plane.board_number == 'RA-32001'


class SeatViewsetTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_get_list(self):
        seat = baker.make("Seat")

        r = self.client.get('/api/seats/')
        data = r.json()['results']

        assert seat.id == data[0]['id']
        assert seat.row_number == data[0]['row_number']
        assert len(data) == 1

    def test_create_seat(self):
        plane = baker.make("Plane")

        r = self.client.post('/api/seats/', {
            'plane': plane.id,
            'row_number': 12,
            'seat_letter': 'A',
        })

        new_seat_id = r.json()['id']
        seat = Seat.objects.filter(id=new_seat_id).first()

        assert r.status_code == 201
        assert Seat.objects.count() == 1
        assert seat.plane_id == plane.id
        assert seat.row_number == 12
        assert seat.seat_letter == 'A'

    def test_delete_seat(self):
        seats = baker.make("Seat", _quantity=10)

        r = self.client.get('/api/seats/')
        assert len(r.json()['results']) == 10

        seat_id_to_delete = seats[3].id
        self.client.delete(f'/api/seats/{seat_id_to_delete}/')

        r = self.client.get('/api/seats/')
        data = r.json()['results']

        assert len(data) == 9
        assert seat_id_to_delete not in [i['id'] for i in data]

    def test_update_seat(self):
        seat = baker.make("Seat")
        plane = baker.make("Plane")

        r = self.client.put(f'/api/seats/{seat.id}/', {
            'plane': plane.id,
            'row_number': 15,
            'seat_letter': 'B',
        }, content_type='application/json')

        assert r.status_code == 200

        seat.refresh_from_db()
        assert seat.plane_id == plane.id
        assert seat.row_number == 15
        assert seat.seat_letter == 'B'


class TicketViewsetTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_get_list(self):
        ticket = baker.make("Ticket")

        r = self.client.get('/api/tickets/')
        data = r.json()['results']

        assert ticket.id == data[0]['id']
        assert str(ticket.price) in str(data[0]['price'])
        assert len(data) == 1

    def test_create_ticket(self):
        client = baker.make(User)
        flight = baker.make("Flight")
        seat = baker.make("Seat")

        r = self.client.post('/api/tickets/', {
            'client': client.id,
            'flight': flight.id,
            'seat': seat.id,
            'price': '12500.00',
            'purchase_date': '2026-12-07',
        })

        new_ticket_id = r.json()['id']
        ticket = Ticket.objects.filter(id=new_ticket_id).first()

        assert r.status_code == 201
        assert Ticket.objects.count() == 1
        assert ticket.client_id == client.id
        assert ticket.flight_id == flight.id
        assert ticket.seat_id == seat.id
        assert str(ticket.price) == '12500.00'
        assert str(ticket.purchase_date) == '2026-12-07'

    def test_delete_ticket(self):
        tickets = baker.make("Ticket", _quantity=10)

        r = self.client.get('/api/tickets/')
        assert len(r.json()['results']) == 10

        ticket_id_to_delete = tickets[3].id
        self.client.delete(f'/api/tickets/{ticket_id_to_delete}/')

        r = self.client.get('/api/tickets/')
        data = r.json()['results']

        assert len(data) == 9
        assert ticket_id_to_delete not in [i['id'] for i in data]

    def test_update_ticket(self):
        ticket = baker.make("Ticket")
        client = baker.make(User)
        flight = baker.make("Flight")
        seat = baker.make("Seat")

        r = self.client.put(f'/api/tickets/{ticket.id}/', {
            'client': client.id,
            'flight': flight.id,
            'seat': seat.id,
            'price': '15000.00',
            'purchase_date': '2026-12-08',
        }, content_type='application/json')

        assert r.status_code == 200

        ticket.refresh_from_db()
        assert ticket.client_id == client.id
        assert ticket.flight_id == flight.id
        assert ticket.seat_id == seat.id
        assert str(ticket.price) == '15000.00'
        assert str(ticket.purchase_date) == '2026-12-08'
