
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator

from django.urls import reverse
from django.conf import settings

from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str

from .models import Profile
from .serializers import RegisterSerializer, ProfileSerializer
import base64
import os

from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build



User = get_user_model()
def send_gmail_api_email(recipient, subject, message):
    credentials = Credentials(
        token=None,
        refresh_token=os.getenv('GMAIL_REFRESH_TOKEN'),
        token_uri='https://oauth2.googleapis.com/token',
        client_id=os.getenv('GMAIL_CLIENT_ID'),
        client_secret=os.getenv('GMAIL_CLIENT_SECRET'),
        scopes=['https://www.googleapis.com/auth/gmail.send']
    )

    service = build(
        'gmail',
        'v1',
        credentials=credentials,
        cache_discovery=False
    )

    email_message = MIMEText(message)
    email_message['to'] = recipient
    email_message['from'] = os.getenv('GMAIL_SENDER_EMAIL')
    email_message['subject'] = subject

    encoded_message = base64.urlsafe_b64encode(
        email_message.as_bytes()
    ).decode()

    service.users().messages().send(
        userId='me',
        body={'raw': encoded_message}
    ).execute()

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        profile, created = Profile.objects.get_or_create(
            user=self.request.user
        )
        return profile


@api_view(['POST'])
@permission_classes([AllowAny])
def forgot_password(request):
    email = request.data.get('email', '').strip()

    if not email:
        return Response(
            {'message': 'Email is required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.filter(email__iexact=email).first()

    if user:
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)

        reset_link = (
            f"{settings.FRONTEND_URL}/reset-password/{uid}/{token}/"
        )

        message = (
            'Click the link below to reset your HireMate AI password:\n\n'
            f'{reset_link}\n\n'
            'If you did not request this, please ignore this email.'
        )

        try:
            send_gmail_api_email(
                recipient=user.email,
                subject='HireMate AI - Password Reset',
                message=message
            )

        except Exception as error:
            print("GMAIL API ERROR:", repr(error), flush=True)

            return Response(
                {'message': 'Unable to send reset email. Please try again later.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    return Response({
        'message': 'If an account exists with this email, a password reset link has been sent.'
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def reset_password(request):
    uid = request.data.get('uid')
    token = request.data.get('token')
    new_password = request.data.get('new_password')

    if not uid or not token or not new_password:
        return Response(
            {'message': 'All fields are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        user_id = force_str(urlsafe_base64_decode(uid))
        user = User.objects.get(pk=user_id)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        return Response(
            {'message': 'Invalid reset link.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not default_token_generator.check_token(user, token):
        return Response(
            {'message': 'Reset link is invalid or expired.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        from django.contrib.auth.password_validation import validate_password
        validate_password(new_password, user=user)
    except Exception as error:
        return Response(
            {'message': list(error.messages)},
            status=status.HTTP_400_BAD_REQUEST
        )

    user.set_password(new_password)
    user.save()

    return Response({
        'message': 'Password reset successful. You can now log in.'
    })
