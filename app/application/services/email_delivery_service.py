
import logging

from app.application.components.retry_component import RetryComponent
from app.application.models.email_message import EmailMessage
from app.application.ports.outbound.email_sender_port import (
    EmailSenderPort,
)

logger = logging.getLogger(__name__)


class EmailDeliveryService:

    def __init__(
        self,
        email_sender: EmailSenderPort,
        retry_component: RetryComponent,
    ) -> None:
        self.email_sender = email_sender
        self.retry_component = retry_component

    async def deliver(self, message: EmailMessage) -> None:

        logger.info(
            "Starting email delivery to %s",
            message.recipient,
        )

        await self.retry_component.execute(
            lambda: self.email_sender.send_email(message)
        )

        logger.info(
            "Email delivery completed for %s",
            message.recipient,
        )
