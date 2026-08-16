from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.document_group import DocumentGroup, DocumentGroupCreate, DocumentGroupUpdate
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class DocumentGroupsResource(BaseResource):
    async def get(self, document_group_uid: str) -> DocumentGroup:
        data = await self._get(f"/document-groups/{document_group_uid}")
        return DocumentGroup.model_validate(data)

    async def list(
        self,
        *,
        query: str | None = None,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        version: int | None = None,
        condition: int | None = None,
        start_position: str | None = None,
        role: int | None = None,
    ) -> list[DocumentGroup]:
        params: dict[str, Any] = {
            "query": query,
            "limit": limit,
            "offset": offset,
            "version": version,
            "condition": condition,
            "start_position": start_position,
            "role": role,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/document-groups", params=params)
        return [DocumentGroup.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[DocumentGroup]:
        async def fetch_page(offset: int, limit: int) -> list[DocumentGroup]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)

    async def create(self, data: DocumentGroupCreate) -> DocumentGroup:
        payload = await self._post("/document-groups", json=data.model_dump(exclude_none=True))
        return DocumentGroup.model_validate(payload)

    async def update(self, document_group_uid: str, data: DocumentGroupUpdate) -> DocumentGroup:
        payload = await self._patch(
            f"/document-groups/{document_group_uid}", json=data.model_dump(exclude_none=True)
        )
        return DocumentGroup.model_validate(payload)

    async def delete(self, document_group_uid: str) -> DocumentGroup:
        payload = await self._delete(f"/document-groups/{document_group_uid}")
        return DocumentGroup.model_validate(payload)
