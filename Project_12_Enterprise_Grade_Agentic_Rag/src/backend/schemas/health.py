from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


class ReadinessResponse(BaseModel):
    status: Literal[
        "ready",
        "degraded",
        "not_ready",
    ]
    dependencies: dict[str, str]


class SystemInfoResponse(BaseModel):
    application: str
    version: str
    environment: str