
from typing import Protocol

from app.application.models.email_message import EmailMessage


class EmailSenderPort(Protocol):

    async def send_email(self, message: EmailMessage) -> None:
        """Send an email through an external provider."""
        ...
