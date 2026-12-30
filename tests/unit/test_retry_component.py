
from unittest.mock import AsyncMock

import pytest

from app.application.components.retry_component import RetryComponent
from app.application.exceptions.email_exceptions import (
    RetryableEmailError,
    RetryExhaustedError,
)


@pytest.mark.asyncio
async def test_retry_succeeds_on_second_attempt(monkeypatch):

    sleep_mock = AsyncMock()
    monkeypatch.setattr(
        "app.application.components.retry_component.asyncio.sleep",
        sleep_mock,
    )

    operation = AsyncMock(
        side_effect=[
            RetryableEmailError("Temporary failure"),
            None,
        ]
    )

    retry = RetryComponent(max_retries=3)

    await retry.execute(operation)

    assert operation.await_count == 2
    sleep_mock.assert_awaited_once_with(1.0)


@pytest.mark.asyncio
async def test_retry_exhaustion(monkeypatch):

    sleep_mock = AsyncMock()
    monkeypatch.setattr(
        "app.application.components.retry_component.asyncio.sleep",
        sleep_mock,
    )

    operation = AsyncMock(
        side_effect=RetryableEmailError("Service unavailable")
    )

    retry = RetryComponent(max_retries=3)

    with pytest.raises(RetryExhaustedError) as exc_info:
        await retry.execute(operation)

    assert exc_info.value.attempts == 4
    assert operation.await_count == 4

    assert [
        call.args[0] for call in sleep_mock.await_args_list
    ] == [1.0, 2.0, 4.0]


@pytest.mark.asyncio
async def test_permanent_failure_is_not_retried(monkeypatch):

    sleep_mock = AsyncMock()
    monkeypatch.setattr(
        "app.application.components.retry_component.asyncio.sleep",
        sleep_mock,
    )

    from app.application.exceptions.email_exceptions import (
        PermanentEmailError,
    )

    operation = AsyncMock(
        side_effect=PermanentEmailError("Invalid recipient")
    )

    retry = RetryComponent(max_retries=3)

    with pytest.raises(PermanentEmailError):
        await retry.execute(operation)

    assert operation.await_count == 1
    sleep_mock.assert_not_awaited()
