from django.utils import timezone
from rest_framework.permissions import BasePermission


class TotpRequired(BasePermission):
    message = "Для выполнения операции необходимо пройти проверку TOTP."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if not request.session.get('totp_activated', False):
            return False

        totp_timeout = request.session.get('totp_timeout')

        if not totp_timeout:
            return False

        if timezone.now().timestamp() >= float(totp_timeout):
            request.session['totp_activated'] = False
            request.session.pop('totp_timeout', None)
            return False

        return True