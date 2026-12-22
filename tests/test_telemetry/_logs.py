from typing import TYPE_CHECKING

from fastapi.telemetry._api import _USE_LEGACY_LOGS

if TYPE_CHECKING or _USE_LEGACY_LOGS:
    from opentelemetry import _logs as api_logs
    from opentelemetry.exporter.otlp.proto.http import _log_exporter as log_exporter
    from opentelemetry.sdk import _logs as sdk_logs
    from opentelemetry.sdk._logs import export
else:  # pragma: no cover - OpenTelemetry >= 1.46
    from opentelemetry import logs as api_logs
    from opentelemetry.exporter.otlp.proto.http import log_exporter
    from opentelemetry.sdk import logs as sdk_logs
    from opentelemetry.sdk.logs import export

NoOpLoggerProvider = api_logs.NoOpLoggerProvider
SeverityNumber = api_logs.SeverityNumber
LoggerProvider = sdk_logs.LoggerProvider
LogRecordProcessor = sdk_logs.LogRecordProcessor
InMemoryLogRecordExporter = export.InMemoryLogRecordExporter
SimpleLogRecordProcessor = export.SimpleLogRecordProcessor
OTLPLogExporter = log_exporter.OTLPLogExporter
