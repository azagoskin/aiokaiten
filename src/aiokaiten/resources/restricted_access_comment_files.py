from __future__ import annotations

from typing import Any

from ..models.restricted_access_file import (
    CommentFile,
    RestrictedAccessFileUpdate,
)
from .base import BaseResource


class RestrictedAccessCommentFilesResource(BaseResource):
    async def attach(
        self,
        card_uid: str,
        comment_uid: str,
        *,
        content: bytes,
        filename: str,
        content_type: str | None = None,
    ) -> CommentFile:
        payload = await self._post(
            f"/cards/{card_uid}/comments/{comment_uid}/files",
            files={"file": (filename, content, content_type)},
        )
        return self._load(CommentFile, payload)

    async def get(
        self, card_uid: str, comment_uid: str, file_id: str
    ) -> CommentFile:
        data = await self._get(
            f"/cards/{card_uid}/comments/{comment_uid}/files/{file_id}"
        )
        return self._load(CommentFile, data)

    async def get_content_url(
        self,
        card_uid: str,
        comment_uid: str,
        file_id: str,
        *,
        download: bool = False,
    ) -> str:
        """Возвращает подписанную ссылку на содержимое файла
        (эндпоинт отвечает 302)."""
        params: dict[str, Any] = {"download": download}
        response = await self._raw(
            "GET",
            f"/cards/{card_uid}/comments/{comment_uid}/files/{file_id}/content",
            params=params,
        )
        return response.headers["location"]

    async def update(
        self,
        card_uid: str,
        comment_uid: str,
        file_id: str,
        data: RestrictedAccessFileUpdate,
    ) -> CommentFile:
        payload = await self._patch(
            f"/cards/{card_uid}/comments/{comment_uid}/files/{file_id}",
            json=self._dump(data),
        )
        return self._load(CommentFile, payload)

    async def delete(
        self, card_uid: str, comment_uid: str, file_id: str
    ) -> str:
        payload = await self._delete(
            f"/cards/{card_uid}/comments/{comment_uid}/files/{file_id}"
        )
        return str(payload["id"])
