from __future__ import annotations

from typing import Any

from .base import BaseResource


class DocumentSchemasResource(BaseResource):
    async def get(
        self, schema_id: str = "latest", *, schema_format: str | None = None
    ) -> Any:
        """Возвращает схему данных документа.

        ``schema_id`` — ``"latest"`` для текущей версии либо
        ``"v{number}"`` (например, ``"v25"``). ``schema_format`` —
        ``"draft-06"`` (по умолчанию, JSON Schema) или
        ``"prosemirror"`` (санитизированные node/mark спеки
        ProseMirror). Форма ответа существенно различается в
        зависимости от формата, поэтому она не типизирована
        отдельной моделью и возвращается как есть.
        """
        params: dict[str, Any] = {}
        if schema_format is not None:
            params["format"] = schema_format
        return await self._get(
            f"/document-schemas/{schema_id}", params=params or None
        )
