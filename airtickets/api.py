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

from airtickets.models import Aeroport, AeroportPhoto, Flight, Plane, Seat, Ticket, Profile
from airtickets.serializers import AeroportSerializer, AeroportPhotoSerializer, FlightSerializer, PlaneSerializer, SeatSerializer, TicketSerializer, ClientSerializer

from rest_framework.permissions import IsAuthenticated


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
    mixins.UpdateModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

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

            return qs

        return qs.filter(client=self.request.user)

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
    queryset = User.objects.filter(profile__role=Profile.Role.client).select_related('profile')
    serializer_class = ClientSerializer
    pagination_class = pagination.PageNumberPagination
    permission_classes = [IsAuthenticated]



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
            'is_authenticated': self.request.user.is_authenticated
        }

        if self.request.user.is_authenticated:
            data.update({
                "username": self.request.user.username,
                "id": self.request.user.id,
                "role": self.request.user.profile.role,
                "is_superuser": self.request.user.is_superuser,
            })

        return Response(data=data)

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
    def activate_user(self, *args, **kwargs):
        pass