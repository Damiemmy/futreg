from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags

def send_verification_email(user, verification_link):

    subject = "Verify your email - Codemant"

    html_content = render_to_string(
        "emails/verify_email.html",
        {
            "user": user,
            "link": verification_link
        }
    )

    text_content = strip_tags(html_content)

    email = EmailMultiAlternatives(
        subject,
        text_content,
        "damisaemmanuel778@gmail.com",
        [user.email]
    )

    email.attach_alternative(html_content, "text/html")
    email.send()
