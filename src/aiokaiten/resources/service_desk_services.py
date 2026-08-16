from __future__ import annotations

from ..models.service_desk import ServiceDeskService
from .base import BaseResource


class ServiceDeskServicesResource(BaseResource):
    async def list(self) -> list[ServiceDeskService]:
        data = await self._get("/service-desk/services")
        return [ServiceDeskService.model_validate(item) for item in data]
