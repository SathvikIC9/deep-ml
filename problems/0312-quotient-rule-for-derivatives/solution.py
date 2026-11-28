import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    g = np.poly1d(g_coeffs)
    h = np.poly1d(h_coeffs)
    g_prime = np.polyder(g)
    h_prime = np.polyder(h)
    g_value = g(x)
    h_value = h(x)
    g_prime_value = g_prime(x)
    h_prime_value = h_prime(x)
    derivative = (g_prime_value * h_value - g_value * h_prime_value) / (h_value ** 2)

    return float(derivative)

    # Your code here
    pass