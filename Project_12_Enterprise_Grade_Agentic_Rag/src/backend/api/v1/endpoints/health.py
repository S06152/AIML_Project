from fastapi import APIRouter, Response, status

from src.backend.core.config import get_settings
from src.backend.infrastructure.storage.garage import (
    GarageStorage,
)
from src.backend.schemas.health import (
    HealthResponse,
    ReadinessResponse,
    SystemInfoResponse,
)

router = APIRouter(tags=["System"])

settings = get_settings()


@router.get(
    "/health",
    response_model=HealthResponse,
)
def health():
    return HealthResponse(
        status="healthy",
        service=settings.app_name,
        version=settings.app_version,
    )


@router.get(
    "/live",
    response_model=HealthResponse,
)
def liveness():
    return HealthResponse(
        status="alive",
        service=settings.app_name,
        version=settings.app_version,
    )


@router.get(
    "/ready",
    response_model=ReadinessResponse,
)
def readiness(response: Response):
    garage_status = GarageStorage().check_connection()

    dependencies = {
        "garage": garage_status,
    }

    if garage_status == "healthy":
        overall_status = "ready"

    elif (
        garage_status == "not_configured"
        and not settings.garage_required
    ):
        overall_status = "degraded"

    else:
        overall_status = "not_ready"
        response.status_code = (
            status.HTTP_503_SERVICE_UNAVAILABLE
        )

    return ReadinessResponse(
        status=overall_status,
        dependencies=dependencies,
    )


@router.get(
    "/system/info",
    response_model=SystemInfoResponse,
)
def system_info():
    return SystemInfoResponse(
        application=settings.app_name,
        version=settings.app_version,
        environment=settings.environment,
    )