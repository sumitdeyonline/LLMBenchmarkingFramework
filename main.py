import json
import os
import streamlit as st
from src.config import MODELS
from src.dataset import DATASET
from src.model import run_model
from src.evaluator import evaluate_response
from src.metrics import compute_cost

# Ensure results directory exists
os.makedirs("results", exist_ok=True)

    
def main():
    if "is_running" not in st.session_state:
        st.session_state.is_running = False
    if "results" not in st.session_state:
        st.session_state.results = []
    if "run_trigger" not in st.session_state:
        st.session_state.run_trigger = False

    st.sidebar.title("Select Models")
    selected_models = []
    
    for model in MODELS:
        # Disable sidebar while is_running evaluates to True
        if st.sidebar.checkbox(model['name'], value=True, disabled=st.session_state.is_running):
            selected_models.append(model)
            
    def trigger():
        st.session_state.is_running = True
        st.session_state.run_trigger = True

    # Disable button while running
    st.sidebar.button("Start Benchmark", type="primary", disabled=st.session_state.is_running, on_click=trigger)
    
    st.title("LLM Benchmark Results")

    if st.session_state.run_trigger:
        if not selected_models:
            st.warning("Please select at least one model to benchmark.")
            st.session_state.is_running = False
            st.session_state.run_trigger = False
            st.rerun()
            
        results = []
    
        with st.spinner("Running benchmarks in the background..."):
            for model in selected_models:
                model_results = {
                    "model": model["name"],
                    "latency": [],
                    "cost": [],
                    "quality": []
                }
        
                for item in DATASET:
                    response, latency, tokens = run_model(model, item["question"])
                    quality = evaluate_response(response, item["reference"],item["question"])
                    cost = compute_cost(tokens, model["cost_per_1k_tokens"])
        
                    model_results["latency"].append(latency)
                    model_results["cost"].append(cost)
                    model_results["quality"].append(quality)
        
                summary = {
                    "Model": model["name"],
                    "Avg Latency(Seconds)": sum(model_results["latency"]) / len(DATASET),
                    "Avg Cost(USD)": sum(model_results["cost"]) / len(DATASET),
                    "Quality Benchmark(0-10)": sum(model_results["quality"]) / len(DATASET)
                }
        
                results.append(summary)
    
        # Complete run
        st.session_state.results = results
        st.session_state.is_running = False
        st.session_state.run_trigger = False
        st.rerun()

    else:
        # Show previous results if available
        if st.session_state.results:
            st.write("### Summary Table")
            st.dataframe(st.session_state.results)
            
            st.write("### Detailed List")
            for r in st.session_state.results:
                st.json(r)
                
            print("\n=== Benchmark Results ===")
            for r in st.session_state.results:
                print(r)
        else:
            st.info("Select LLMs from the sidebar to start benchmarking.")

if __name__ == "__main__":
    main()
