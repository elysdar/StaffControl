# app/infrastructure/decorators.py
import time
from uuid import UUID
from app.domain.entities import Employee


class LoggingEmployeeRepositoryDecorator:
    def __init__(self, inner, logger) -> None:
        self._inner = inner
        self._logger = logger

    async def get(self, employee_id: UUID) -> Employee | None:
        self._logger.info("employees.get id=%s", employee_id)
        start = time.monotonic()
        try:
            return await self._inner.get(employee_id)
        finally:
            elapsed_ms = (time.monotonic() - start) * 1000
            self._logger.info("employees.get done in %.3f ms", elapsed_ms)

    async def upsert(self, employee: Employee) -> Employee:
        return await self._inner.upsert(employee)

    async def set_status(self, employee_id: UUID, status) -> None:
        return await self._inner.set_status(employee_id, status)


class CachingEmployeeRepositoryDecorator:
    def __init__(self, inner, cache, ttl: int = 60) -> None:
        self._inner = inner
        self._cache = cache
        self._ttl = ttl

    async def get(self, employee_id: UUID) -> Employee | None:
        key = f"emp:{employee_id}"
        cached = await self._cache.get(key)
        if cached is not None:
            return cached
        emp = await self._inner.get(employee_id)
        if emp is not None:
            await self._cache.set(key, emp, ex=self._ttl)
        return emp

    async def upsert(self, employee: Employee) -> Employee:
        emp = await self._inner.upsert(employee)
        await self._cache.set(f"emp:{emp.id}", emp, ex=self._ttl)
        return emp

    async def set_status(self, employee_id: UUID, status) -> None:
        await self._inner.set_status(employee_id, status)
        if hasattr(self._cache, "delete"):
            await self._cache.delete(f"emp:{employee_id}")