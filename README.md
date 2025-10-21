# Random Number Generation & Simulation Projects

This repository contains educational projects focused on random number generation, statistical analysis, and simulation techniques using custom implementations without external random libraries.

## 📁 Repository Structure

```
se/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── LICENSE                            # MIT License
├── notebooks/                         # Jupyter notebooks
│   ├── random-generation/            # Random number generation exercises
│   │   ├── custom-random-generator.ipynb
│   │   └── dice-simulation.ipynb
│   └── physics-simulation/            # Physics simulation projects
│       └── projectile-simulation.ipynb
└── docs/                             # Documentation
    ├── random-generator-guide.md
    └── simulation-methods.md
```

## 🎯 Projects Overview

### 1. Custom Random Number Generator
**Location**: `notebooks/random-generation/custom-random-generator.ipynb`

A complete implementation of a Linear Congruential Generator (LCG) with:
- ✅ Custom `RandomGenerator` class without external libraries
- ✅ Multiple generation methods (floats, integers, lists)
- ✅ Random selection with/without repetition
- ✅ Comprehensive error handling
- ✅ Statistical validation and testing

**Key Features**:
- LCG algorithm: `seed = (multiplier × seed + increment) mod modulus`
- Support for different data types (float, int, string)
- Histogram visualization for different data types
- Chi-squared test for uniformity validation

### 2. Dice Simulation & Analysis
**Location**: `notebooks/random-generation/dice-simulation.ipynb`

Advanced dice simulation with statistical analysis:
- ✅ 100 dice launches with multiple simulations
- ✅ Fixed seed testing (deterministic behavior)
- ✅ 10,000 launches with histogram analysis
- ✅ Uniformity testing with chi-squared statistic
- ✅ Quality tests (period detection, autocorrelation)

**Statistical Tests**:
- Chi-squared test for uniformity
- Autocorrelation analysis
- Period detection
- Distribution quality assessment

### 3. Physics Projectile Simulation
**Location**: `notebooks/physics-simulation/projectile-simulation.ipynb`

Interactive projectile physics simulation:
- ✅ Real-time ball physics with gravity
- ✅ Ground collision and bouncing
- ✅ Energy loss through restitution
- ✅ Interactive GUI with parameter controls
- ✅ 60 FPS animation system

**Physics Features**:
- Gravity simulation (980 m/s²)
- Ground collision detection
- Energy loss modeling
- Real-time parameter adjustment

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Jupyter Notebook
- Matplotlib
- IPython widgets (for interactive simulations)

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/random-simulation-projects.git
cd random-simulation-projects
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run Jupyter Notebook**:
```bash
jupyter notebook
```

### Quick Start

1. **Random Number Generation**:
   - Open `notebooks/random-generation/custom-random-generator.ipynb`
   - Run all cells to see the complete implementation

2. **Dice Simulation**:
   - Open `notebooks/random-generation/dice-simulation.ipynb`
   - Execute cells sequentially for statistical analysis

3. **Physics Simulation**:
   - Open `notebooks/physics-simulation/projectile-simulation.ipynb`
   - Run all cells to launch the interactive simulation

## 📊 Key Algorithms

### Linear Congruential Generator (LCG)
```python
# Core LCG formula
seed = (multiplier × seed + increment) mod modulus
random_value = seed / modulus
```

**Parameters Used**:
- Multiplier: 1664525
- Increment: 1013904223
- Modulus: 2^32 (or 2^15 for smaller examples)

### Statistical Tests
- **Chi-squared test**: Validates uniformity of distributions
- **Autocorrelation**: Tests independence of generated values
- **Period detection**: Ensures long period before repetition

## 🧪 Testing & Validation

Each project includes comprehensive testing:
- ✅ Unit tests for all methods
- ✅ Statistical validation
- ✅ Error handling verification
- ✅ Performance analysis
- ✅ Visual validation through histograms

## 📈 Results & Analysis

### Random Generator Quality
- **Period**: 2^32 (very long, no repetition in practical use)
- **Uniformity**: Chi-squared tests consistently pass (< 11.07)
- **Independence**: Autocorrelation values near zero
- **Distribution**: Excellent uniformity across all value ranges

### Physics Simulation
- **Real-time performance**: 60 FPS smooth animation
- **Physics accuracy**: Proper gravity and collision modeling
- **User interaction**: Responsive parameter adjustment
- **Visual feedback**: Clear trajectory and bouncing effects

## 🔬 Educational Value

These projects demonstrate:
- **Algorithm implementation**: Custom random number generation
- **Statistical analysis**: Chi-squared tests, uniformity validation
- **Physics simulation**: Real-time interactive modeling
- **Data visualization**: Histograms, probability distributions
- **Software engineering**: Error handling, testing, documentation

## 📚 Learning Outcomes

After completing these projects, you will understand:
- How pseudo-random number generators work
- Statistical methods for validating randomness
- Physics simulation techniques
- Interactive GUI development
- Data visualization principles
- Software testing and validation

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Report bugs or issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

Created as educational projects for learning random number generation and simulation techniques.

## 🔗 Related Resources

- [Linear Congruential Generator - Wikipedia](https://en.wikipedia.org/wiki/Linear_congruential_generator)
- [Statistical Tests for Randomness](https://en.wikipedia.org/wiki/Randomness_tests)
- [Physics Simulation Techniques](https://en.wikipedia.org/wiki/Physics_engine)

---

**Note**: These projects are designed for educational purposes and demonstrate fundamental concepts in random number generation and simulation. For production use, consider using established libraries like NumPy's random module or Python's built-in random module.
