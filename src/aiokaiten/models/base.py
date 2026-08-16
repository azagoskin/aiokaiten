from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class KaitenModel(BaseModel):
    """Базовый класс для всех сущностей API.

    ``extra="ignore"``, чтобы недокументированные/новые поля API не ломали парсинг, и
    ``populate_by_name=True``, чтобы модели можно было собрать как из оригинальных имён
    полей API, так и из объявленных алиасов.
    """

    model_config = ConfigDict(populate_by_name=True, extra="ignore")
