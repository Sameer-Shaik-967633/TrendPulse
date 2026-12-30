
import asyncio
import logging
from collections.abc import Awaitable, Callable
from typing import TypeVar

from app.application.exceptions.email_exceptions import (
    RetryableEmailError,
    RetryExhaustedError,
)

logger = logging.getLogger(__name__)

T = TypeVar("T")


class RetryComponent:

    def __init__(
        self,
        max_retries: int = 3,
        initial_delay: float = 1.0,
        backoff_multiplier: float = 2.0,
    ) -> None:
        if max_retries < 0:
            raise ValueError("max_retries cannot be negative")

        if initial_delay < 0:
            raise ValueError("initial_delay cannot be negative")

        if backoff_multiplier < 1:
            raise ValueError("backoff_multiplier must be >= 1")

        self.max_retries = max_retries
        self.initial_delay = initial_delay
        self.backoff_multiplier = backoff_multiplier

    async def execute(
        self,
        operation: Callable[[], Awaitable[T]],
    ) -> T:

        total_attempts = self.max_retries + 1
        delay = self.initial_delay

        for attempt in range(1, total_attempts + 1):
            try:
                return await operation()

            except RetryableEmailError as exc:

                if attempt == total_attempts:
                    logger.error(
                        "Email operation failed after %d attempts",
                        total_attempts,
                        exc_info=True,
                    )
                    raise RetryExhaustedError(
                        attempts=total_attempts
                    ) from exc

                logger.warning(
                    "Email attempt %d failed. Retrying in %s seconds.",
                    attempt,
                    delay,
                )

                await asyncio.sleep(delay)
                delay *= self.backoff_multiplier

        raise RuntimeError("Unexpected retry execution state")
