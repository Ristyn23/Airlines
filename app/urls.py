
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.conf import settings
from debug_toolbar.toolbar import debug_toolbar_urls

from airtickets.api import AeroportViewSet, AeroportPhotoViewSet, FlightViewSet, PlaneViewSet, SeatViewSet, TicketViewSet, ProfileViewSet, ClientViewSet


router = DefaultRouter()
router.register('aeroports', AeroportViewSet, 'aeroports')
router.register('aeroport_photos', AeroportPhotoViewSet, 'aeroport_photos')
router.register('flights', FlightViewSet, 'flights')
router.register('planes', PlaneViewSet, 'planes')
router.register('seats', SeatViewSet, 'seats')
router.register('tickets', TicketViewSet, 'tickets')
router.register('profile', ProfileViewSet, 'profile')
router.register('clients', ClientViewSet, 'clients')


urlpatterns = [
    path('api/', include(router.urls)),
    path('admin/', admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) \
  + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) \
  + debug_toolbar_urls()
