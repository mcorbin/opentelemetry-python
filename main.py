from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    BatchSpanProcessor,
    ConsoleSpanExporter,
)
import os
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource, SERVICE_NAME, PROCESS_PID
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.trace import set_tracer_provider

import time
import cProfile

resource = Resource(attributes={SERVICE_NAME: "test", PROCESS_PID: os.getpid()})

endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4318")
exporter = OTLPSpanExporter(endpoint=f"{endpoint}/v1/traces")
span_processor = BatchSpanProcessor(exporter)
tracer_provider = TracerProvider(resource=resource)
tracer_provider.add_span_processor(span_processor)

set_tracer_provider(tracer_provider)

tracer = tracer_provider.get_tracer("test")


def hello_trace():
    with tracer.start_as_current_span("foo"):
        pass


if __name__ == "__main__":
    for x in range(300000):
        hello_trace()
    tracer_provider.force_flush()
