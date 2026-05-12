# Latent Market Manifold

A sophisticated quantitative engine for visualizing financial market dynamics through high-dimensional latent space projections. This project employs advanced dimensionality reduction techniques (PCA, t-SNE, UMAP) to map complex multi-asset price movements into a 3D manifold, revealing hidden structures, volatility regimes, and market trajectories.

## Features

- **Multi-Dimensional Projection**: Transition from high-dimensional asset space to a readable 3D manifold.
- **Dynamic Feature Engineering**: Automated calculation of returns, volatility, and momentum indicators.
- **Advanced Visualization**: Interactive 3D trajectories using Plotly for browser-based exploration.
- **Regime Identification**: Color-coded visualization based on volatility or other financial metrics.

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Usage

Run the main analysis engine:

```bash
python main.py
```

This will generate a synthetic market dataset, process the features, and launch an interactive 3D visualization in your default web browser.

## Architecture

- `main.py`: Entry point for data generation and the analysis pipeline.
- `model.py`: Dimensionality reduction logic (PCA/t-SNE/UMAP).
- `features.py`: Financial indicator calculation.
- `visualizer.py`: Plotly-based interactive 3D rendering.
- `data_loader.py`: Utility for loading and cleaning market data.

---
Developed by **Prince Maurya**.
