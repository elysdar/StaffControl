from unittest.mock import AsyncMock, MagicMock
import pytest
from app.application.strategies import DocxRenderingStrategy, PdfRenderingStrategy


class TestDocxRenderingStrategy:
    @pytest.mark.asyncio
    async def test_render_calls_engine_with_correct_args(self, sample_hr_event, sample_employee):
        mock_engine = MagicMock()
        mock_engine.render.return_value = b"DOCX_CONTENT"
        strategy = DocxRenderingStrategy(mock_engine)
        template = MagicMock(file_path="/templates/vacation.docx")

        result = await strategy.render(sample_hr_event, sample_employee, template)

        mock_engine.render.assert_called_once_with(
            sample_hr_event, sample_employee, "/templates/vacation.docx"
        )
        assert result == b"DOCX_CONTENT"

    @pytest.mark.asyncio
    async def test_render_uses_executor_for_blocking_call(self, sample_hr_event, sample_employee):
        mock_engine = MagicMock()
        mock_engine.render.return_value = b"DOCX_CONTENT"
        strategy = DocxRenderingStrategy(mock_engine)
        template = MagicMock(file_path="/templates/vacation.docx")

        with pytest.MonkeyPatch.context() as mp:
            mock_loop = MagicMock()
            mock_loop.run_in_executor = AsyncMock(return_value=b"DOCX_CONTENT")
            mp.setattr("asyncio.get_running_loop", lambda: mock_loop)
            await strategy.render(sample_hr_event, sample_employee, template)

        mock_loop.run_in_executor.assert_called_once()


class TestPdfRenderingStrategy:
    @pytest.mark.asyncio
    async def test_render_returns_bytes(self, sample_hr_event, sample_employee):
        mock_engine = MagicMock()
        mock_engine.render.return_value = b"PDF_CONTENT"
        strategy = PdfRenderingStrategy(mock_engine)
        template = MagicMock(file_path="/templates/vacation.pdf")

        result = await strategy.render(sample_hr_event, sample_employee, template)

        assert result == b"PDF_CONTENT"
        assert isinstance(result, bytes)