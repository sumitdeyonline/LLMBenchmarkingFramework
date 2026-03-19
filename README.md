# LLM Benchmarking Framework

This repository provides a customizable Python script to benchmark various Large Language Models (LLMs) and evaluate their performance based on Time to First Token (TTFT), Throughput, Cost, Privacy, and Quality.

## Setup

It is highly recommended to use a virtual environment:
```bash
uv init
uv venv
source .venv/bin/activate
uv add -r requirements.txt
```

## Running the Benchmark

The framework comes with a robust mock mode to demonstrate functionality without requiring API keys or expensive local hardware setups.

Run the mock benchmark:
```bash
streamlit run main.py
```


## Tradeoffs Report

This is a practical, production-style Python benchmarking framework to compare multiple LLMs measure latency, throughput, and cost, and evaluate quality vs speed tradeoffs—with explicit consideration of latency, and cost constraints.
