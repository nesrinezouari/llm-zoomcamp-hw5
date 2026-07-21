import time
from dataclasses import dataclass, field
from datetime import datetime

from rag_helper import RAGBase
from SQLiteSpanExporter import SQLiteSpanExporter
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor

provider = TracerProvider()
provider.add_span_processor(
    SimpleSpanProcessor(SQLiteSpanExporter("traces.db"))
)
trace.set_tracer_provider(provider)

tracer = trace.get_tracer("llm-zoomcamp")
class RAGTraced (RAGBase):


    count = 0;
       
    def rag (self,query):
        count = 0
        with tracer.start_as_current_span("Rag") as span:
          return super().rag(query) 

    def llm(self, prompt):
        
        with tracer.start_as_current_span("llm") as span:
           start_time = time.time()
           response = self._call_llm(prompt)
           response_time = time.time() - start_time
           self._log_response(prompt, response, response_time,span)
           return super().llm(prompt)

    def _call_llm(self, prompt):
        input_messages = [
            {"role": "developer", "content": self.instructions},
            {"role": "user", "content": prompt}
        ]
        response = self.llm_client.responses.create(
            model=self.model,
            input=input_messages
        )
        return response

    def _log_response(self, prompt, response, response_time,span):
        usage = response.usage
        span.set_attribute("input_tokens", usage.input_tokens)
        span.set_attribute("output_tokens", usage.output_tokens)

    def search( self, query, num_results=5) :
        with tracer.start_as_current_span("Search") as span:
          return super().search(query,num_results=num_results)
       

    
