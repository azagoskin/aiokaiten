from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.document import Document, DocumentCreate, DocumentUpdate
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class DocumentsResource(BaseResource):
    async def get(self, document_uid: str) -> Document:
        data = await self._get(f"/documents/{document_uid}")
        return Document.model_validate(data)

    async def list(
        self,
        *,
        query: str | None = None,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        version: int | None = None,
        condition: int | None = None,
        fields: str | None = None,
        start_position: str | None = None,
        include_search_preview: bool | None = None,
    ) -> list[Document]:
        params: dict[str, Any] = {
            "query": query,
            "limit": limit,
            "offset": offset,
            "version": version,
            "condition": condition,
            "fields": fields,
            "start_position": start_position,
            "include_search_preview": include_search_preview,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/documents", params=params)
        return [Document.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[Document]:
        async def fetch_page(offset: int, limit: int) -> list[Document]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)

    async def create(self, data: DocumentCreate) -> Document:
        payload = await self._post("/documents", json=data.model_dump(exclude_none=True))
        return Document.model_validate(payload)

    async def update(self, document_uid: str, data: DocumentUpdate) -> Document:
        payload = await self._patch(
            f"/documents/{document_uid}", json=data.model_dump(exclude_none=True)
        )
        return Document.model_validate(payload)

    async def delete(self, document_uid: str) -> Document:
        payload = await self._delete(f"/documents/{document_uid}")
        return Document.model_validate(payload)
