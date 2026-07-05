# Optimal Trading Using Signals

This repository provides an implementation of the concepts and mathematical framework presented in the research paper ["Optimal trading using signals" by Hadrien De March and Charles-Albert Lehalle](https://arxiv.org/pdf/1811.03718v1). The paper introduces a novel approach to address the uncertainty arising from using thresholds on signals in trading algorithms. It proposes the Inventory Asymptotic Behaviour (IAB) Theorem, which models the distribution of inventory over time under specific trading conditions.

---

## Core Concept

### Problem Statement
In algorithmic trading, signals are often used to guide trading decisions. When thresholds are applied to these signals, uncertainty arises regarding the behavior of the inventory (the number of assets bought or sold). This paper develops a mathematical framework to quantify this uncertainty and provides tools to manage it effectively.

### Key Contributions
1. **Inventory Asymptotic Behaviour (IAB) Theorem**: A theorem that provides the full probability distribution of inventory at any point in time for a continuous-time trading model driven by signals.
2. **Approximation Schemes**: Since the control problem related to signal thresholding does not have a closed-form solution, the paper introduces approximation methods to manage the associated uncertainty.
3. **Generalization**: The IAB Theorem can be applied to traditional trading algorithms post-execution, making it broadly applicable.

### Practical Applications
- Designing trading algorithms with better control over inventory uncertainty.
- Post-execution analysis of trading strategies to evaluate their behavior under signal thresholding.
- Understanding the structural properties of signals used in execution algorithms.

---

## Repository Overview

This repository contains Python and PyTorch code that implements the theoretical results and algorithms described in the paper. It provides tools to simulate trading scenarios, calculate inventory distributions, and evaluate different approximation schemes for managing uncertainty.

---

## Features

### 1. **Signal Thresholding Simulation**
   - Simulate trading algorithms that operate based on signal thresholds.
   - Observe the evolution of inventory over time under varying signal conditions.

### 2. **Inventory Asymptotic Behaviour (IAB) Calculation**
   - Compute the probability distribution of inventory for a given signal and trading speed.
   - Validate the theoretical results of the IAB Theorem with numerical simulations.

### 3. **Approximation Schemes**
   - Implement various approximation methods proposed in the paper to control signal threshold uncertainty.
   - Compare the performance of these schemes using cost functions.

### 4. **Experimental Framework**
   - Tools for running experiments and visualizing results.
   - Evaluate the impact of different parameters (e.g., signal thresholds, trading speed) on inventory distribution and trading performance.

---

## Installation

### Prerequisites
- Python >= 3.8
- PyTorch >= 1.9.0
- NumPy
- Matplotlib

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/optimal-trading-signals.git
   cd optimal-trading-signals
   ```
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

### Running Simulations
The main simulation script is located in `src/simulation.py`. To run a sample simulation:
```bash
python src/simulation.py --config configs/example_config.json
```

### Visualizing Results
Results from simulations are stored in the `outputs` directory. To visualize the inventory distributions and other metrics:
```bash
python src/visualize.py --input outputs/simulation_results.json
```

### Custom Configurations
Modify the configuration files in the `configs` directory to experiment with different signal thresholds, trading speeds, and cost functions.

---

## Project Structure

```
optimal-trading-signals/
├── configs/                 # Configuration files for simulations
├── data/                    # Example data files and sample signals
├── outputs/                 # Generated results and visualizations
├── src/                     # Source code
│   ├── simulation.py        # Core simulation script
│   ├── iab_theorem.py       # Inventory Asymptotic Behaviour calculations
│   ├── approximations.py    # Implementation of approximation schemes
│   ├── utils.py             # Utility functions
│   └── visualize.py         # Visualization tools
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

---

## Examples

### Example 1: Simulating a Basic Signal Thresholding Algorithm
Run the simulation with a predefined configuration:
```bash
python src/simulation.py --config configs/basic_threshold.json
```
This will generate inventory evolution plots and statistics based on the specified signal.

---

## Contributing

We welcome contributions to improve the implementation or extend its functionality. Please follow these steps:
1. Fork the repository.
2. Create a new branch with a descriptive name.
3. Make your changes and write tests where applicable.
4. Submit a pull request with a detailed description of your changes.

---

## References

- Hadrien De March, Charles-Albert Lehalle. "Optimal trading using signals." arXiv preprint arXiv:1811.03718 (2018). [Link to Paper](https://arxiv.org/pdf/1811.03718v1)

---

## License

This repository is licensed under the MIT License. See the `LICENSE` file for more information.

---

By implementing the concepts from the paper, this repository aims to provide researchers and practitioners with a practical tool to explore the dynamics of trading algorithms driven by signals.