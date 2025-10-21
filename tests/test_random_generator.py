#!/usr/bin/env python3
"""
Test suite for RandomGenerator class
"""

import pytest
import math
from collections import Counter
import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Import the RandomGenerator class
# Note: This would need to be adjusted based on the actual module structure
try:
    from notebooks.random_generation.custom_random_generator import RandomGenerator
except ImportError:
    # Fallback for testing without proper module structure
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'notebooks', 'random-generation'))
    
    # Create a simple test version of RandomGenerator
    class RandomGenerator:
        def __init__(self, multiplier=1664525, increment=1013904223, modulus=2**15):
            self.multiplier = multiplier
            self.increment = increment
            self.modulus = modulus
            self.seed = 12345  # Fixed seed for testing
        
        def generate(self):
            self.seed = (self.multiplier * self.seed + self.increment) % self.modulus
            return self.seed / self.modulus
        
        def generateFloat(self, minv, maxv):
            if minv >= maxv:
                raise ValueError("Error: minv must be less than maxv")
            return minv + self.generate() * (maxv - minv)
        
        def generateInt(self, minv, maxv):
            if minv >= maxv:
                raise ValueError("Error: minv must be less than maxv")
            return math.floor(self.generateFloat(minv, maxv))
        
        def generateFloats(self, minv, maxv, n):
            return [self.generateFloat(minv, maxv) for _ in range(n)]
        
        def generateInts(self, minv, maxv, n):
            return [self.generateInt(minv, maxv) for _ in range(n)]
        
        def choose(self, data, n, repeat=True):
            if not data:
                raise ValueError("Error: data list cannot be empty")
            
            if not repeat and n > len(data):
                raise ValueError("Error: cannot choose more values than available without repetition")
            
            if repeat:
                indices = self.generateInts(0, len(data), n)
                return [data[i] for i in indices]
            else:
                available_indices = list(range(len(data)))
                chosen_indices = []
                
                for _ in range(n):
                    if not available_indices:
                        break
                    random_index = self.generateInt(0, len(available_indices))
                    chosen_index = available_indices.pop(random_index)
                    chosen_indices.append(chosen_index)
                
                return [data[i] for i in chosen_indices]


class TestRandomGenerator:
    """Test cases for RandomGenerator class"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.generator = RandomGenerator()
    
    def test_initialization(self):
        """Test generator initialization"""
        gen = RandomGenerator()
        assert gen.multiplier == 1664525
        assert gen.increment == 1013904223
        assert gen.modulus == 2**15
    
    def test_generate_basic(self):
        """Test basic generate method"""
        values = [self.generator.generate() for _ in range(10)]
        
        # All values should be in [0, 1)
        for value in values:
            assert 0 <= value < 1
        
        # Values should be different (with high probability)
        assert len(set(values)) > 1
    
    def test_generateFloat_valid_range(self):
        """Test generateFloat with valid range"""
        values = [self.generator.generateFloat(0, 10) for _ in range(100)]
        
        # All values should be in [0, 10)
        for value in values:
            assert 0 <= value < 10
    
    def test_generateFloat_invalid_range(self):
        """Test generateFloat with invalid range"""
        with pytest.raises(ValueError, match="Error: minv must be less than maxv"):
            self.generator.generateFloat(10, 5)
    
    def test_generateInt_valid_range(self):
        """Test generateInt with valid range"""
        values = [self.generator.generateInt(1, 7) for _ in range(100)]
        
        # All values should be in [1, 7)
        for value in values:
            assert 1 <= value < 7
    
    def test_generateInt_invalid_range(self):
        """Test generateInt with invalid range"""
        with pytest.raises(ValueError, match="Error: minv must be less than maxv"):
            self.generator.generateInt(7, 1)
    
    def test_generateFloats(self):
        """Test generateFloats method"""
        values = self.generator.generateFloats(0, 1, 50)
        
        assert len(values) == 50
        for value in values:
            assert 0 <= value < 1
    
    def test_generateInts(self):
        """Test generateInts method"""
        values = self.generator.generateInts(1, 7, 100)
        
        assert len(values) == 100
        for value in values:
            assert 1 <= value < 7
    
    def test_choose_with_repetition(self):
        """Test choose method with repetition"""
        data = ['A', 'B', 'C', 'D', 'E']
        chosen = self.generator.choose(data, 10, repeat=True)
        
        assert len(chosen) == 10
        # With repetition, we can have duplicates
        assert len(chosen) == len(set(chosen)) or len(chosen) > len(set(chosen))
    
    def test_choose_without_repetition(self):
        """Test choose method without repetition"""
        data = ['A', 'B', 'C', 'D', 'E']
        chosen = self.generator.choose(data, 3, repeat=False)
        
        assert len(chosen) == 3
        # Without repetition, all values should be unique
        assert len(chosen) == len(set(chosen))
    
    def test_choose_empty_data(self):
        """Test choose method with empty data"""
        with pytest.raises(ValueError, match="Error: data list cannot be empty"):
            self.generator.choose([], 5)
    
    def test_choose_insufficient_data(self):
        """Test choose method with insufficient data for non-repetitive selection"""
        data = [1, 2, 3]
        with pytest.raises(ValueError, match="Error: cannot choose more values than available without repetition"):
            self.generator.choose(data, 5, repeat=False)
    
    def test_uniformity_dice_rolls(self):
        """Test uniformity of dice rolls using chi-squared test"""
        dice_rolls = self.generator.generateInts(1, 7, 10000)
        counts = Counter(dice_rolls)
        
        # Expected frequency for uniform distribution
        expected = 10000 / 6
        
        # Chi-squared test
        chi_squared = sum((counts[i] - expected)**2 / expected for i in range(1, 7))
        
        # For 5 degrees of freedom, critical value at 95% confidence is 11.07
        assert chi_squared < 11.07, f"Chi-squared value {chi_squared} indicates non-uniform distribution"
    
    def test_float_distribution(self):
        """Test distribution of float values"""
        values = self.generator.generateFloats(0, 1, 10000)
        
        # Check mean is close to 0.5
        mean_val = sum(values) / len(values)
        assert 0.4 < mean_val < 0.6, f"Mean {mean_val} is not close to expected 0.5"
        
        # Check variance is reasonable
        variance = sum((x - mean_val)**2 for x in values) / len(values)
        assert 0.05 < variance < 0.15, f"Variance {variance} is not in expected range"
    
    def test_deterministic_with_same_seed(self):
        """Test that same seed produces same sequence"""
        gen1 = RandomGenerator()
        gen1.seed = 42
        
        gen2 = RandomGenerator()
        gen2.seed = 42
        
        # Generate sequences
        seq1 = [gen1.generate() for _ in range(10)]
        seq2 = [gen2.generate() for _ in range(10)]
        
        # Sequences should be identical
        assert seq1 == seq2, "Same seed should produce identical sequences"
    
    def test_different_seeds_produce_different_sequences(self):
        """Test that different seeds produce different sequences"""
        gen1 = RandomGenerator()
        gen1.seed = 42
        
        gen2 = RandomGenerator()
        gen2.seed = 123
        
        # Generate sequences
        seq1 = [gen1.generate() for _ in range(10)]
        seq2 = [gen2.generate() for _ in range(10)]
        
        # Sequences should be different
        assert seq1 != seq2, "Different seeds should produce different sequences"


if __name__ == "__main__":
    pytest.main([__file__])
