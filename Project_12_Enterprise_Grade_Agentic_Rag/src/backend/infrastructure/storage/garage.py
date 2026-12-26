import logging

import boto3
from botocore.config import Config
from botocore.exceptions import (
    BotoCoreError,
    ClientError,
)

from src.backend.core.config import get_settings

logger = logging.getLogger(__name__)


class GarageStorage:

    def __init__(self):
        self.settings = get_settings()

    def is_configured(self) -> bool:
        return all(
            [
                self.settings.garage_endpoint,
                self.settings.garage_access_key,
                self.settings.garage_secret_key,
                self.settings.garage_bucket,
            ]
        )

    def create_client(self):
        if not self.is_configured():
            raise RuntimeError(
                "Garage configuration is incomplete"
            )

        return boto3.client(
            "s3",
            endpoint_url=self.settings.garage_endpoint,
            aws_access_key_id=self.settings.garage_access_key,
            aws_secret_access_key=self.settings.garage_secret_key,
            region_name=self.settings.garage_region,
            config=Config(
                signature_version="s3v4",
                connect_timeout=3,
                read_timeout=5,
                retries={"max_attempts": 1},
                s3={"addressing_style": "path"},
            ),
        )

    def check_connection(self) -> str:
        if not self.is_configured():
            return "not_configured"

        try:
            client = self.create_client()

            client.head_bucket(
                Bucket=self.settings.garage_bucket
            )

            return "healthy"

        except (BotoCoreError, ClientError):
            logger.warning(
                "Garage connectivity check failed"
            )
            return "unavailable"

        except Exception:
            logger.exception(
                "Unexpected Garage connectivity failure"
            )
            return "unavailable"