
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmailMessage(BaseModel):
    model_config = ConfigDict(frozen=True)

    recipient: EmailStr
    subject: str = Field(min_length=1, max_length=998)
    body: str = Field(min_length=1)
    content_type: Literal["text/plain", "text/html"] = "text/html"

    cc: tuple[EmailStr, ...] = ()
    bcc: tuple[EmailStr, ...] = ()
