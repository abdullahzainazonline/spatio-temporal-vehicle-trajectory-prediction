# Spatio-Temporal Vehicle Trajectory Prediction

**Graph-augmented LSTM sequence modeling and physics-constrained multi-vehicle trajectory simulation for intelligent transportation systems.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15%2B-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![NetworkX](https://img.shields.io/badge/NetworkX-3.0%2B-2C5AA0)](https://networkx.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)

---

## Overview & Problem Statement

Accurate short- and long-horizon vehicle trajectory prediction is a core building block for autonomous navigation, advanced driver assistance systems (ADAS), and traffic flow forecasting. Raw coordinate sequences alone often miss spatial interactions (lane topology, neighboring vehicles) and vehicle-specific physical constraints.

This project addresses trajectory prediction from two complementary angles:
1. **Spatio-Temporal Knowledge Graph + LSTM Pipeline (`Spatio_Temporal_Trajectory_Prediction.ipynb`):** Models spatial and temporal relationships from NGSIM-format vehicle telemetry as a NetworkX graph, generates Node2Vec-style graph embeddings, and trains a TensorFlow/Keras LSTM to forecast future `(x, y)` coordinates.
2. **Physics-Constrained Multi-Scenario Simulator (`Trajectory_Demonstration.py`):** Generates and visualizes realistic 2D trajectories across multiple vehicle classes (`car`, `truck`, `motorcycle`) and driving maneuvers (highway lane changes, 90-degree intersection turns, curved roads, emergency braking, and overtaking).

---

## Key Features & Technical Highlights

- **Spatio-Temporal Knowledge Graph:** Constructs vehicle-frame interaction graphs with NetworkX to capture spatial proximity and temporal transitions.
- **Graph Representation Learning:** Generates Node2Vec-style embeddings to enrich tabular kinematic features before sequence modeling.
- **LSTM Sequence Forecasting:** TensorFlow/Keras `Sequential` LSTM architecture with `EarlyStopping`, `ReduceLROnPlateau`, and `ModelCheckpoint` callbacks.
- **Synthetic Fallback Data Generator:** Automatically generates NGSIM-schema synthetic trajectories (`Vehicle_ID`, `Frame_ID`, `Local_X`, `Local_Y`, `v_Vel`, `v_Acc`, `Lane_ID`, etc.) if `dataset.xlsx` is not present locally.
- **Multi-Class Vehicle Dynamics Simulator:** Enforces vehicle-specific limits (`max_speed`, `max_acc`, `max_decel`, `max_turn_rate`, dimensions) across 5 distinct driving scenarios and multi-vehicle interaction plots.

---

## System Architecture / Pipeline

```mermaid
flowchart LR
    A["NGSIM Telemetry (dataset.xlsx) or Synthetic Fallback"] --> B["Preprocessing & Feature Engineering"]
    B --> C["Spatio-Temporal Knowledge Graph (NetworkX)"]
    C --> D["Node2Vec Graph Embeddings"]
    B --> E["Sequence Windowing"]
    D --> E
    E --> F["LSTM Trajectory Model (TensorFlow/Keras)"]
    F --> G["Future (x, y) Path Predictions & Evaluation"]
    H["Physics-Constrained Scenario Simulator"] --> I["Multi-Vehicle Maneuver Visualizations"]
```

---

## Project Structure

```text
spatio-temporal-vehicle-trajectory-prediction/
├── Spatio_Temporal_Trajectory_Prediction.ipynb   # End-to-end KG + Node2Vec + LSTM pipeline
├── Trajectory_Demonstration.py                   # Multi-scenario physics simulator & visualizer
├── setup_environment.py                          # Dependency installer & import verifier
├── requirements.txt                              # Python package requirements
├── docs/
│   └── analysis_report.md                        # Technical analysis & improvement roadmap
├── .gitignore
└── README.md
```

---

## Installation & Usage

### 1. Clone the Repository
```bash
git clone https://github.com/abdullahzainazonline/spatio-temporal-vehicle-trajectory-prediction.git
cd spatio-temporal-vehicle-trajectory-prediction
```

### 2. Install Dependencies
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```
Alternatively, run the included environment verification script:
```bash
python setup_environment.py
```

### 3. Run the Multi-Scenario Trajectory Simulator
```bash
python Trajectory_Demonstration.py
```

### 4. Run the Spatio-Temporal KG + LSTM Notebook
Place your NGSIM-format `dataset.xlsx` in the repository root (optional—if omitted, the notebook automatically generates synthetic NGSIM-like trajectories), then launch Jupyter:
```bash
jupyter notebook Spatio_Temporal_Trajectory_Prediction.ipynb
```

---

## Results & Observations

- **Dataset Coverage (Notebook Run):** Loaded `100,000` trajectory rows across `211` unique vehicles (`25` NGSIM columns), yielding `2,204` training sequences and `552` test sequences with 4-step `(x, y)` prediction targets (`(552, 4, 2)`).
- **Known Baseline Limitation:** In the recorded notebook training run, raw/uncleaned values in the source Excel subset produced `loss: nan` / `mae: nan` during LSTM training—documented in [`docs/analysis_report.md`](docs/analysis_report.md) along with the planned remediation steps.
- **Benchmark & Visuals Placeholder:** *Add updated RMSE/ADE/FDE metrics and exported trajectory plots from `Trajectory_Demonstration.py` here after re-running on cleaned data.*

---

## Author

> **Abdullah Zain** — AI Engineer  
> GitHub: `https://github.com/abdullahzainazonline` | LinkedIn: `<YOUR_LINKEDIN_URL>`
