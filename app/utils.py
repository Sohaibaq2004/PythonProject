# utils.py
from twilio.rest import Client
from django.conf import settings

def send_whatsapp_message(to, message):
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    
    client.messages.create(
        from_='whatsapp:+14155238886',  # Twilio Sandbox number
        body=message,
        to=f'whatsapp:{to}'  # receiver phone number
    )
