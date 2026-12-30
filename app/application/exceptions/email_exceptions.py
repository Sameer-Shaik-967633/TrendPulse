
class EmailDeliveryError(Exception):
    """Base exception for email delivery failures."""


class RetryableEmailError(EmailDeliveryError):
    """Failure that may succeed when retried."""


class PermanentEmailError(EmailDeliveryError):
    """Failure that should not be retried."""


class RetryExhaustedError(EmailDeliveryError):
    """All configured retry attempts have failed."""

    def __init__(self, attempts: int):
        self.attempts = attempts
        super().__init__(
            f"Email delivery failed after {attempts} attempts."
        )
