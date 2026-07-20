from rag_helper import RAGBase

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor

from sqlite_span_exporter import SQLiteSpanExporter

def init_global_tracer():
    provider = TracerProvider()
    provider.add_span_processor(
        SimpleSpanProcessor(SQLiteSpanExporter())
    )
    trace.set_tracer_provider(provider)
    
    return trace.get_tracer("llm-zoomcamp")


class RAGTraced(RAGBase):

    def __init__(self, tracer, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.tracer = tracer

    def search(self, query, num_results=5):
        with self.tracer.start_as_current_span("search") as span:
            try:
                results = super().search(query, num_results)
            finally:
                span.set_attribute("query", query[:100])
                span.set_attribute("results", len(results))
            
        return results

    def llm(self, prompt):
        with self.tracer.start_as_current_span("llm") as span:
            try:
                response, usage = super().llm(prompt)
            finally:
                span.set_attribute("prompt", prompt[:100])
                span.set_attribute("response", (response.output_text)[:100])
                span.set_attribute("input_tokens", usage.input_tokens)
                span.set_attribute("output_tokens", usage.output_tokens)

        return response


    def rag(self, query):
        with self.tracer.start_as_current_span("rag") as span:
            try:
                answer = super().rag(query)
            finally:
                span.set_attribute("query", query[:100])
                span.set_attribute("answer", answer[:100])

        return answer
