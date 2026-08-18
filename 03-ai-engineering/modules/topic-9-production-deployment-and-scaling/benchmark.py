"""
Benchmarks a running model-serving endpoint the way you'd validate a
real deployment: hit the actual HTTP API repeatedly and measure what a
real client would experience, reusing the metrics from Topic 4
(TTFT, inter-token latency, throughput) but measured externally rather
than in-process.

Usage:
    # in one terminal, from applied-ai's topic-7 app/ folder:
    uvicorn main:app --port 8000

    # in another terminal, from this folder:
    python benchmark.py [--url http://localhost:8000] [--requests 10]
"""
import argparse
import statistics
import time

import httpx

DEFAULT_API_KEY = "dev-only-key-change-me"  # matches Applied AI Topic 7's app/.env.example default


def benchmark(base_url: str, num_requests: int, api_key: str):
    questions = [
        "How many sick days do I get?",
        "What's the home office stipend?",
        "How many annual leave days do I get?",
    ]
    headers = {"Authorization": f"Bearer {api_key}"}

    latencies = []
    with httpx.Client(timeout=60.0) as client:
        print(f"Warming up (loading the model on first request)...")
        client.post(f"{base_url}/ask", json={"question": questions[0]}, headers=headers)

        print(f"Running {num_requests} requests against {base_url}/ask ...\n")
        for i in range(num_requests):
            question = questions[i % len(questions)]
            start = time.time()
            response = client.post(f"{base_url}/ask", json={"question": question}, headers=headers)
            elapsed = time.time() - start

            if response.status_code != 200:
                print(f"  request {i+1}: FAILED ({response.status_code}) {response.text}")
                continue

            body = response.json()
            latencies.append(elapsed)
            print(f"  request {i+1}: {elapsed:.2f}s (server-reported: {body['latency_seconds']}s)")

    if not latencies:
        print("\nNo successful requests -- is the server running?")
        return

    print(f"\n--- Results over {len(latencies)} successful requests ---")
    print(f"  mean latency:   {statistics.mean(latencies):.2f}s")
    print(f"  median latency: {statistics.median(latencies):.2f}s")
    print(f"  p95 latency:    {sorted(latencies)[int(len(latencies) * 0.95)]:.2f}s" if len(latencies) > 1 else "  p95 latency: n/a (need >1 request)")
    print(f"  min / max:      {min(latencies):.2f}s / {max(latencies):.2f}s")
    print(f"\n  Implied max sequential throughput: {1/statistics.mean(latencies):.2f} requests/sec "
          f"(a single, non-batched instance -- Topic 8's batching would raise this substantially)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--requests", type=int, default=10)
    parser.add_argument("--api-key", default=DEFAULT_API_KEY)
    args = parser.parse_args()
    benchmark(args.url, args.requests, args.api_key)
