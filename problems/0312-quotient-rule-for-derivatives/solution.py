import numpy as np

def calc_func(coeffs:list , x:float) -> float: 
    multiplier = 1
    ans = 0
    for i in reversed(coeffs):
        ans += (i*multiplier)
        multiplier *= x
    return ans

def deri(coeffs:list) -> list:
    n = len(coeffs)
    result = []
    for i in range(0,n-1):
        new_coeff = coeffs[i]*(n-1-i)
        result.append(new_coeff)
    return result

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    
    f'(x) = ( g'(x)*h(x) - h'(x)*g(x) ) / (h(x))^2
    
    """
    
    
    return (calc_func(deri(g_coeffs),x) * calc_func(h_coeffs , x) - calc_func(deri(h_coeffs),x) * calc_func(g_coeffs,x))/ (calc_func(h_coeffs,x)**2)
    