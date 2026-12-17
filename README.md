# AI-Powered Demand Forecasting & Inventory Optimization Copilot

An AI-powered supply chain decision-support application combining machine learning, inventory optimization, retrieval-augmented generation (RAG), and agentic AI.

## Project Overview

This project aims to develop an intelligent inventory management copilot capable of:

- Forecasting product demand across multiple stores.
- Calculating safety stock, reorder points, EOQ, and target inventory.
- Identifying stockout and overstock risks.
- Optimizing inventory allocation across warehouses.
- Simulating supply chain what-if scenarios.
- Answering inventory policy questions using RAG.
- Executing supply chain tools through a Gemini-powered LangGraph agent.

## Technology Stack

- Python, Pandas, NumPy, Scikit-learn, XGBoost
- Google OR-Tools
- Gemini API, LangGraph, MCP
- Sentence Transformers, ChromaDB
- FastAPI, PostgreSQL, SQLAlchemy
- Streamlit, Plotly
- Docker, GitHub Actions

## Dataset

The project initially uses the Kaggle Store Item Demand Forecasting Challenge dataset.

Additional operational datasets, including warehouse inventory, supplier information, lead times, and holding costs, will be generated synthetically and explicitly identified as synthetic.

## Project Status

Currently in development.

This repository will be updated progressively as forecasting, inventory optimization, AI capabilities, testing, and deployment are implemented.