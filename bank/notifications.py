from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from core import settings

class Notification:
    """
    A central notification handler for sending user-related notifications.
    """

    @staticmethod
    def send_email(subject, recipient_email, template_name, context):
        """
        Sends an email using the specified template and context.
        """
        from_email = settings.DEFAULT_FROM_EMAIL
        html_message = render_to_string(template_name, context)

        email = EmailMessage(subject, html_message, from_email, [recipient_email])
        email.content_subtype = "html" 
        email.send()

    @classmethod
    def send_welcome_email(cls, user):
        """
        Sends a welcome email to the user.
        """
        subject = "Welcome to Our Platform!"
        template_name = "emails/welcome_email.html"
        full_name = f"{user.first_name} {user.last_name}"  
        context = {
            "full_name": full_name,  
        }
        cls.send_email(subject, user.email, template_name, context)

    @classmethod
    def send_login_notification(cls, user, ip_address):
        """
        Sends a login notification email to the user with the login IP address.
        """
        subject = "Login Notification"
        template_name = "emails/login_notification.html"
        context = {
            "user": user,
            "ip_address": ip_address,  
            "current_year": 2024,
        }
        cls.send_email(subject, user.email, template_name, context)

