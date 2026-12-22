from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import pagination, serializers

from django.contrib.auth.models import User
from django.contrib.auth import logout as django_logout
from django.contrib.auth import login as django_login
from django.contrib.auth import authenticate
from django.db.models import Count, Avg, Min, Max

from airtickets.models import (
    Aeroport, AeroportPhoto, Flight, Plane,
    Seat, Ticket, Profile
)
from airtickets.serializers import (
    AeroportSerializer, AeroportPhotoSerializer,
    FlightSerializer, PlaneSerializer, SeatSerializer,
    TicketSerializer, ClientSerializer
)
from airtickets.permissions import TotpRequired

from rest_framework.permissions import IsAuthenticated

import pyotp
from datetime import timedelta
from django.utils import timezone


class AeroportViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Aeroport.objects.all()
    serializer_class = AeroportSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        name = self.request.query_params.get('name')
        city = self.request.query_params.get('city')
        country = self.request.query_params.get('country')
        iata_code = self.request.query_params.get('iata_code')

        if name:
            qs = qs.filter(name__icontains=name)
        if city:
            qs = qs.filter(city__icontains=city)
        if country:
            qs = qs.filter(country__icontains=country)
        if iata_code:
            qs = qs.filter(iata_code__icontains=iata_code)

        return qs

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("*")
        )
        return Response(self.StatsSerializer(instance=stats).data)


class AeroportPhotoViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = AeroportPhoto.objects.all()
    serializer_class = AeroportPhotoSerializer


class FlightViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Flight.objects.all()
    serializer_class = FlightSerializer

    def get_queryset(self):
        qs = super().get_queryset().select_related(
            'depature_aeroport',
            'arrival_aeroport',
            'plane'
        )

        number = self.request.query_params.get('number')
        depature_aeroport = self.request.query_params.get('depature_aeroport')
        arrival_aeroport = self.request.query_params.get('arrival_aeroport')
        plane = self.request.query_params.get('plane')
        depature_date = self.request.query_params.get('depature_date')
        arrival_date = self.request.query_params.get('arrival_date')
        price = self.request.query_params.get('price')
        depature_time = self.request.query_params.get('depature_time')
        arrival_time = self.request.query_params.get('arrival_time')

        if number:
            qs = qs.filter(number__icontains=number)
        if depature_aeroport:
            qs = qs.filter(depature_aeroport_id=depature_aeroport)
        if arrival_aeroport:
            qs = qs.filter(arrival_aeroport_id=arrival_aeroport)
        if plane:
            qs = qs.filter(plane_id=plane)
        if depature_date:
            qs = qs.filter(depature_date=depature_date)
        if arrival_date:
            qs = qs.filter(arrival_date=arrival_date)
        if price:
            qs = qs.filter(price=price)
        if depature_time:
            qs = qs.filter(depature_time=depature_time)
        if arrival_time:
            qs = qs.filter(arrival_time=arrival_time)

        return qs

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()
        avg_price = serializers.FloatField(allow_null=True)
        min_price = serializers.FloatField(allow_null=True)
        max_price = serializers.FloatField(allow_null=True)

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("*"),
            avg_price=Avg("price"),
            min_price=Min("price"),
            max_price=Max("price"),
        )
        return Response(self.StatsSerializer(instance=stats).data)


class PlaneViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Plane.objects.all()
    serializer_class = PlaneSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        model = self.request.query_params.get('model')
        board_number = self.request.query_params.get('board_number')

        if model:
            qs = qs.filter(model__icontains=model)
        if board_number:
            qs = qs.filter(board_number__icontains=board_number)

        return qs

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("*")
        )
        return Response(self.StatsSerializer(instance=stats).data)


class SeatViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Seat.objects.all()
    serializer_class = SeatSerializer

    def get_queryset(self):
        qs = super().get_queryset().select_related('plane')
        plane = self.request.query_params.get('plane')
        row_number = self.request.query_params.get('row_number')
        seat_letter = self.request.query_params.get('seat_letter')

        if plane:
            qs = qs.filter(plane_id=plane)
        if row_number:
            qs = qs.filter(row_number=row_number)
        if seat_letter:
            qs = qs.filter(seat_letter__icontains=seat_letter)

        return qs

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()
        avg_row = serializers.FloatField(allow_null=True)
        min_row = serializers.IntegerField(allow_null=True)
        max_row = serializers.IntegerField(allow_null=True)

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("*"),
            avg_row=Avg("row_number"),
            min_row=Min("row_number"),
            max_row=Max("row_number"),
        )
        return Response(self.StatsSerializer(instance=stats).data)


class TicketViewSet(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        # Покупка билета и его отмена требуют повторного подтверждения через TOTP.
        if self.action in ('create', 'destroy'):
            permission_classes = [IsAuthenticated, TotpRequired]
        else:
            permission_classes = self.permission_classes

        return [permission() for permission in permission_classes]

    def get_queryset(self):
        qs = super().get_queryset().select_related(
            'client',
            'flight',
            'seat'
        )

        if self.request.user.is_superuser:
            client_id = self.request.query_params.get('client')
            if client_id:
                qs = qs.filter(client_id=client_id)
        else:
            qs = qs.filter(client=self.request.user)

        flight = self.request.query_params.get('flight')
        seat = self.request.query_params.get('seat')
        purchase_date = self.request.query_params.get('purchase_date')
        ticket_id = self.request.query_params.get('ticket_id')
        flight_price = self.request.query_params.get('flight_price')

        if ticket_id:
            qs = qs.filter(id=ticket_id)
        if flight_price:
            qs = qs.filter(flight__price=flight_price)
        if flight:
            qs = qs.filter(flight_id=flight)
        if seat:
            qs = qs.filter(seat_id=seat)
        if purchase_date:
            qs = qs.filter(purchase_date=purchase_date)

        return qs

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("*")
        )
        return Response(self.StatsSerializer(instance=stats).data)


class ClientViewSet(
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    GenericViewSet
):
    queryset = User.objects.filter(
        profile__role=Profile.Role.client
    ).select_related('profile')

    serializer_class = ClientSerializer
    pagination_class = pagination.PageNumberPagination
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()

        if self.request.user.is_superuser:
            return qs

        return qs.filter(id=self.request.user.id)

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("*")
        )
        return Response(self.StatsSerializer(instance=stats).data)


class ProfileViewSet(GenericViewSet):
    queryset = User.objects.all()

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()

    @action(detail=False, methods=['GET'], url_path='stats')
    def get_stats(self, request, *args, **kwargs):
        stats = Profile.objects.aggregate(
            count=Count("*")
        )
        return Response(self.StatsSerializer(instance=stats).data)

    @action(detail=False, url_path="me", methods=['GET'])
    def get_me(self, request, *args, **kwargs):
        data = {
            'is_authenticated': self.request.user.is_authenticated,
            'totp_activated': False,
        }

        if self.request.user.is_authenticated:
            # Состояние TOTP хранится в сессии и действительно 30 секунд.
            totp_activated = self.request.session.get('totp_activated', False)
            totp_timeout = self.request.session.get('totp_timeout')

            if totp_activated and totp_timeout:
                if timezone.now().timestamp() < float(totp_timeout):
                    data['totp_activated'] = True
                else:
                    self.request.session['totp_activated'] = False
                    self.request.session.pop('totp_timeout', None)
            elif totp_activated:
                self.request.session['totp_activated'] = False

            data.update({
                "username": self.request.user.username,
                "id": self.request.user.id,
                "role": self.request.user.profile.role,
                "is_superuser": self.request.user.is_superuser,
            })

        return Response(data=data)

    @action(
        detail=False,
        url_path='refresh-totp',
        methods=['POST'],
        permission_classes=[IsAuthenticated],
    )
    def refresh_totp(self, request, *args, **kwargs):
        # Для каждого пользователя создаётся собственный секретный ключ.
        random_str = pyotp.random_base32()
        totp = pyotp.TOTP(random_str)

        profile = request.user.profile
        profile.totp_key = random_str
        profile.save(update_fields=['totp_key'])

        request.session['totp_activated'] = False
        request.session.pop('totp_timeout', None)

        url = totp.provisioning_uri(
            name=request.user.username,
            issuer_name='Airlines',
        )

        return Response({'url': url})

    @action(
        detail=False,
        url_path='validate-totp',
        methods=['POST'],
        permission_classes=[IsAuthenticated],
    )
    def validate_totp(self, request, *args, **kwargs):
        class InnerSerializer(serializers.Serializer):
            key = serializers.CharField()

        serializer = InnerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        totp_key = request.user.profile.totp_key

        if not totp_key:
            return Response({'status': 'not_configured'}, status=400)

        totp = pyotp.TOTP(totp_key)

        if totp.verify(serializer.validated_data['key']):
            request.session['totp_activated'] = True

            # Сохраняем timestamp, чтобы Django JSON-сессия могла его сериализовать.
            request.session['totp_timeout'] = (
                timezone.now() + timedelta(seconds=30)
            ).timestamp()

            return Response({'status': 'ok'})

        request.session['totp_activated'] = False
        request.session.pop('totp_timeout', None)

        return Response({'status': 'resticted'})

    @action(detail=False, url_path="logout", methods=['POST'])
    def logout(self, *args, **kwargs):
        django_logout(self.request)
        return Response()

    @action(detail=False, url_path="login", methods=['POST'])
    def login(self, *args, **kwargs):
        username = self.request.data['username']
        password = self.request.data['password']

        success = False
        status_code = 403

        user = authenticate(username=username, password=password)

        if user:
            success = True
            status_code = 200
            django_login(self.request, user)

        return Response({
            'success': success
        }, status=status_code)

    @action(detail=False, url_path="register", methods=['POST'])
    def register(self, *args, **kwargs):
        username = self.request.data['username']
        password = self.request.data['password']

        User.objects.create_user(
            username=username,
            password=password,
        )

        return Response()

    @action(detail=False, url_path="activate_user", methods=['POST'])
    def activate_user(self, request, *args, **kwargs):
        pass