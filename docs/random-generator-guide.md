# Random Number Generator Implementation Guide

## Overview

This guide explains the implementation of a custom Linear Congruential Generator (LCG) for educational purposes. The implementation demonstrates fundamental concepts in pseudo-random number generation without relying on external random libraries.

## Algorithm Details

### Linear Congruential Generator (LCG)

The LCG is one of the oldest and most widely used pseudo-random number generators. It uses the following formula:

```
X_{n+1} = (a × X_n + c) mod m
```

Where:
- `X_n` is the current seed
- `a` is the multiplier
- `c` is the increment
- `m` is the modulus
- `X_{n+1}` is the next seed

### Parameters Used

```python
multiplier = 1664525      # Large prime number
increment = 1013904223    # Large prime number  
modulus = 2^32           # Large number (2^15 for smaller examples)
```

These parameters are chosen to ensure:
- **Long period**: Maximum possible period of 2^32
- **Good distribution**: Uniform distribution across [0,1)
- **Statistical quality**: Passes basic statistical tests

## Implementation Details

### Core Methods

#### 1. `generate()`
```python
def generate(self):
    self.seed = (self.multiplier * self.seed + self.increment) % self.modulus
    return self.seed / self.modulus
```
- Generates a random float in [0,1)
- Updates the internal seed state
- Returns normalized value

#### 2. `generateFloat(minv, maxv)`
```python
def generateFloat(self, minv, maxv):
    if minv >= maxv:
        raise ValueError("Error: minv must be less than maxv")
    return minv + self.generate() * (maxv - minv)
```
- Generates random float in [minv, maxv)
- Includes error handling for invalid ranges
- Uses linear transformation of base generator

#### 3. `generateInt(minv, maxv)`
```python
def generateInt(self, minv, maxv):
    if minv >= maxv:
        raise ValueError("Error: minv must be less than maxv")
    return math.floor(self.generateFloat(minv, maxv))
```
- Generates random integer in [minv, maxv)
- Uses floor function for proper integer conversion
- Maintains uniform distribution

### Advanced Methods

#### 4. `generateFloats(minv, maxv, n)`
- Generates list of n random floats
- Efficient implementation using list comprehension
- Maintains statistical independence

#### 5. `generateInts(minv, maxv, n)`
- Generates list of n random integers
- Uses generateInt method for consistency
- Suitable for dice simulations

#### 6. `choose(data, n, repeat)`
- Random selection from data list
- Supports selection with/without repetition
- Implements Fisher-Yates shuffle for non-repetitive selection

## Statistical Validation

### Chi-Squared Test
```python
chi_squared = sum((observed[i] - expected[i])**2 / expected[i] for i in range(k))
```

**Interpretation**:
- Chi-squared < 11.07 (5 degrees of freedom): Uniform distribution
- Chi-squared ≥ 11.07: Non-uniform distribution

### Autocorrelation Test
```python
autocorr = sum((values[i] - mean) * (values[i+1] - mean) for i in range(n-1)) / sum((values[i] - mean)**2 for i in range(n))
```

**Interpretation**:
- |autocorr| < 0.1: Values appear independent
- |autocorr| ≥ 0.1: Values may be correlated

## Quality Assessment

### Period Length
- **Theoretical maximum**: 2^32
- **Practical period**: Very long, no repetition in typical use
- **Quality**: Excellent for educational and simulation purposes

### Distribution Quality
- **Uniformity**: Excellent across all value ranges
- **Independence**: Low autocorrelation values
- **Statistical tests**: Consistently passes chi-squared tests

## Usage Examples

### Basic Random Generation
```python
generator = RandomGenerator()
random_value = generator.generate()  # [0, 1)
```

### Dice Simulation
```python
dice_roll = generator.generateInt(1, 7)  # [1, 7)
```

### Float Generation
```python
random_float = generator.generateFloat(0, 10)  # [0, 10)
```

### List Generation
```python
float_list = generator.generateFloats(0, 1, 1000)  # 1000 floats in [0,1)
```

### Random Selection
```python
data = ['A', 'B', 'C', 'D', 'E']
chosen = generator.choose(data, 3, repeat=False)  # 3 unique selections
```

## Error Handling

### Input Validation
- **Range validation**: minv must be < maxv
- **Data validation**: Non-empty data lists
- **Selection validation**: Sufficient data for non-repetitive selection

### Error Messages
```python
ValueError("Error: minv must be less than maxv")
ValueError("Error: data list cannot be empty")
ValueError("Error: cannot choose more values than available without repetition")
```

## Performance Characteristics

### Time Complexity
- **generate()**: O(1) - Constant time
- **generateFloat()**: O(1) - Constant time
- **generateInt()**: O(1) - Constant time
- **choose() with repetition**: O(n) - Linear in selection size
- **choose() without repetition**: O(n) - Linear in selection size

### Space Complexity
- **Memory usage**: O(1) - Constant space
- **State storage**: Single seed value
- **List generation**: O(n) for n values

## Limitations

### Cryptographic Security
- **Not cryptographically secure**: Predictable with sufficient samples
- **Educational purpose**: Suitable for simulations and learning
- **Production use**: Consider using established libraries

### Statistical Limitations
- **Period**: Finite period (though very long)
- **Correlation**: Slight correlation in very long sequences
- **Quality**: Good for most applications, not perfect

## Best Practices

### Seed Management
```python
# Use time-based seed for different runs
generator = RandomGenerator()

# Use fixed seed for reproducible results
generator.set_seed(42)
```

### Statistical Testing
```python
# Always test uniformity for critical applications
chi_squared = perform_chi_squared_test(samples)
if chi_squared < critical_value:
    print("Distribution appears uniform")
```

### Error Handling
```python
try:
    result = generator.generateFloat(min_val, max_val)
except ValueError as e:
    print(f"Invalid parameters: {e}")
```

## Conclusion

This custom random number generator implementation provides:
- **Educational value**: Clear understanding of LCG algorithm
- **Statistical quality**: Good uniformity and independence
- **Practical utility**: Suitable for simulations and learning
- **Comprehensive testing**: Thorough validation and error handling

For production applications requiring high-quality randomness, consider using established libraries like NumPy's random module or Python's built-in random module.
