"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException

class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_add_outside_range(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000001
        b = -0.5
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.add(a, b))

    def test_add_outside_range_2(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000000
        b = -1000001
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.add(a, b))



class TestSubtraction:

    def test_subtract_positive_numbers(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = -1.2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_negative_numbers(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = -2.5
        b = -3.7
        expected = 1.2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_positive_negative(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = -3.7
        expected = 6.2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_negative_positive(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = -2.5
        b = 3.7
        expected = -6.2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_positive_zero(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 0
        expected = 2.5

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_zero_positive(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 0
        b = 2.5
        expected = -2.5

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_zero_negative(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 0
        b = -2.5
        expected = 2.5

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_subtract_outside_range(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000001
        b = -0.5
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.subtract(a, b))

    def test_subtract_outside_range_2(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000000
        b = -1000001
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.subtract(a, b))

class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 4
        expected = 10

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_multiply_outside_range(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000001
        b = -0.5
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.multiply(a, b))

    def test_multiply_outside_range_2(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000000
        b = -1000001
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.multiply(a, b))

class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 0.5
        expected =  5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_negative_numbers(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = -0.5
        expected =  -5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_zero(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 0

        # Assert
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(a, b)

    def test_divide_outside_range(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000001
        b = -0.5
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.divide(a, b))

    def test_divide_outside_range_2(self):
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 1000000
        b = -1000001
        # Assert
        assert pytest.raises(InvalidInputException, lambda: calc.divide(a, b))

