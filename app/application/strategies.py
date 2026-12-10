# app/application/strategies.py
import asyncio
from typing import Protocol
from app.domain.entities import DocumentTemplate, Employee, HREvent


class IDocumentRenderingStrategy(Protocol):
    async def render(
        self, event: HREvent, employee: Employee, template: DocumentTemplate
    ) -> bytes: ...


class DocxRenderingStrategy(IDocumentRenderingStrategy):
    def __init__(self, docx_engine) -> None:
        self._engine = docx_engine

    async def render(
        self, event: HREvent, employee: Employee, template: DocumentTemplate
    ) -> bytes:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(
            None, self._engine.render, event, employee, template.file_path
        )


class PdfRenderingStrategy(IDocumentRenderingStrategy):
    def __init__(self, pdf_engine) -> None:
        self._engine = pdf_engine

    async def render(
        self, event: HREvent, employee: Employee, template: DocumentTemplate
    ) -> bytes:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(
            None, self._engine.render, event, employee, template.file_path
        )


class RenderingStrategyFactory:
    def __init__(self, strategies: dict[str, IDocumentRenderingStrategy]) -> None:
        self._strategies = strategies

    def get(self, template_format: str) -> IDocumentRenderingStrategy:
        fmt = template_format.lower()
        if fmt not in self._strategies:
            raise ValueError(f"Неподдерживаемый формат шаблона: {template_format}")
        return self._strategies[fmt]