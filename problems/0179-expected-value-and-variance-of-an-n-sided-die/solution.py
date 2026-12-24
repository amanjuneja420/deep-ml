def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # E[face value on n-die] = 1/n(1+2+3+4+5+.....+n)
    # (n+1)/2
    

    return ((n+1)/2,(n*n-1)/12)
    