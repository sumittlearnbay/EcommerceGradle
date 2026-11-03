
import time
import asyncio
from typing import List
import threading

from .base_analyzer import BaseAnalyzer, AnalyzerResult
from ..clients.base_client import BaseClient


class PerformanceAnalyzer(BaseAnalyzer):
    """
    Analyzes the performance of an AI model, measuring latency, throughput,
    and token generation speed.
    """

    def __init__(self, client: BaseClient):
        super().__init__(client)

    def run(self,
            prompt: str = "Hello, world!",
            num_requests: int = 5,
            concurrent_requests: int = 1) -> AnalyzerResult:
        """
        Runs the performance analysis.

        Args:
            prompt: The prompt to use for testing.
            num_requests: The total number of requests to make.
            concurrent_requests: The number of concurrent requests to run.

        Returns:
            An AnalyzerResult with performance metrics.
        """
        self.logger.info(f"Starting performance analysis with {num_requests} requests "
                         f"({concurrent_requests} concurrent).")
        metrics = {}
        warnings = []
        errors = []

        try:
            # 1. Time to First Token (for streaming)
            if self.client.supports_streaming():
                ttft = self._measure_time_to_first_token(prompt)
                metrics['time_to_first_token_ms'] = round(ttft * 1000, 2)
                # 2. Tokens per second (for streaming)
                tokens_per_sec, total_time, total_tokens = self._measure_tokens_per_second(prompt)
                metrics['tokens_per_second'] = round(tokens_per_sec, 2)
                metrics['streaming_total_time_s'] = round(total_time, 2)
                metrics['streaming_total_tokens'] = total_tokens
            else:
                warnings.append("Client does not support streaming; TTFT and tokens/sec metrics skipped.")

            # 3. Latency and Throughput (for non-streaming chat)
            latencies = self._run_latency_tests(prompt, num_requests, concurrent_requests)
            if latencies:
                metrics['avg_latency_ms'] = round((sum(latencies) / len(latencies)) * 1000, 2)
                metrics['min_latency_ms'] = round(min(latencies) * 1000, 2)
                metrics['max_latency_ms'] = round(max(latencies) * 1000, 2)
                total_time = sum(latencies)
                metrics['throughput_req_per_sec'] = round(num_requests / total_time, 2) if total_time > 0 else float('inf')
            else:
                errors.append("Latency tests failed to produce results.")

        except Exception as e:
            self.logger.error(f"Performance analysis failed: {e}", exc_info=True)
            errors.append(f"An error occurred during performance analysis: {e}")

        return AnalyzerResult(metrics=metrics, warnings=warnings, errors=errors)

    def _measure_time_to_first_token(self, prompt: str) -> float:
        """Measures the time until the first chunk of a streaming response is received."""
        start_time = time.perf_counter()
        try:
            stream = self.client.stream_chat(prompt)
            next(stream)  # Get the first chunk
            end_time = time.perf_counter()
            return end_time - start_time
        except StopIteration:
            return 0.0 # Stream was empty

    def _measure_tokens_per_second(self, prompt: str):
        """Measures the rate of token generation in a streaming response."""
        start_time = time.perf_counter()
        total_tokens = 0
        # A simple heuristic for token counting (space-separated words)
        # For more accuracy, this would use the client's tokenizer.
        for chunk in self.client.stream_chat(prompt):
            total_tokens += len(chunk.split())
        end_time = time.perf_counter()
        total_time = end_time - start_time
        return total_tokens / total_time if total_time > 0 else 0, total_time, total_tokens

    def _run_latency_tests(self, prompt: str, num_requests: int, concurrency: int) -> List[float]:
        """Runs multiple requests, possibly concurrently, to measure latency."""
        if concurrency > 1:
            # Use asyncio for concurrent requests
            return asyncio.run(self._run_concurrent_requests(prompt, num_requests, concurrency))
        else:
            # Run requests sequentially
            latencies = []
            for _ in range(num_requests):
                start_time = time.perf_counter()
                self.client.chat(prompt)
                end_time = time.perf_counter()
                latencies.append(end_time - start_time)
            return latencies

    async def _run_concurrent_requests(self, prompt: str, num_requests: int, concurrency: int) -> List[float]:
        """Helper for running concurrent requests using asyncio."""
        latencies = []
        # We need a thread-safe way to append latencies
        lock = threading.Lock()

        async def task():
            start_time = time.perf_counter()
            # self.client.chat is a blocking I/O call, so we run it in a thread pool
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, self.client.chat, prompt)
            end_time = time.perf_counter()
            with lock:
                latencies.append(end_time - start_time)

        tasks = [task() for _ in range(num_requests)]
        # Use a semaphore to limit concurrency
        semaphore = asyncio.Semaphore(concurrency)
        async def run_with_semaphore(t):
            async with semaphore:
                await t

        await asyncio.gather(*[run_with_semaphore(t) for t in tasks])
        return latencies


if __name__ == '__main__':
    from ..clients.openai_client import OpenAIClient
    from ..clients.ollama_client import OllamaClient

    def run_analyzer(client, prompt, num_req, concurrent_req):
        print(f"--- Running PerformanceAnalyzer for {client.__class__.__name__} ---")
        analyzer = PerformanceAnalyzer(client=client)
        result = analyzer.analyze(prompt=prompt, num_requests=num_req, concurrent_requests=concurrent_req)
        print(result)
        print("-" * 50)

    # Example 1: OpenAI
    try:
        openai_client = OpenAIClient(model="gpt-3.5-turbo")
        run_analyzer(openai_client, "Tell me a short story.", num_req=3, concurrent_req=1)
        # run_analyzer(openai_client, "Tell me a short story.", num_req=10, concurrent_req=5)
    except (ValueError, ImportError) as e:
        print(f"Skipping OpenAI example: {e}")

    # Example 2: Ollama
    try:
        ollama_client = OllamaClient(model="llama2")
        if ollama_client.health()['status'] == 'ok':
            run_analyzer(ollama_client, "Why is the sky blue?", num_req=3, concurrent_req=1)
            # run_analyzer(ollama_client, "Why is the sky blue?", num_req=10, concurrent_req=3)
        else:
            print("Skipping Ollama example: Server not running.")
    except Exception as e:
        print(f"Skipping Ollama example: {e}")
