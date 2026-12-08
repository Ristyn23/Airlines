
from rest_framework import serializers

from airtickets.models import Aeroport, AeroportPhoto, Flight, Plane, Seat, Ticket
from django.contrib.auth.models import User


class AeroportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aeroport
        fields = '__all__'

class AeroportPhotoSerializer(serializers.ModelSerializer):
    aeroport_instance = AeroportSerializer(source='aeroport', read_only=True)

    class Meta:
        model = AeroportPhoto
        fields = '__all__'


class PlaneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plane
        fields = '__all__'


class FlightSerializer(serializers.ModelSerializer):
    depature_aeroport_instance = AeroportSerializer(source='depature_aeroport', read_only=True)
    arrival_aeroport_instance = AeroportSerializer(source='arrival_aeroport', read_only=True)
    plane_instance = PlaneSerializer(source='plane', read_only=True)

    class Meta:
        model = Flight
        fields = '__all__'


class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = '__all__'


class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = '__all__'


class ClientSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField("get_role")

    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'username', 'email', 'role']

    def get_role(self, instance):
        return instance.profile.role
