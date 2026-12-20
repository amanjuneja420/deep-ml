import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    dic = {}
    mag = np.linalg.norm(gradient)
    dic['magnitude'] = mag
    vec = [0 for _ in range(len(gradient))]
    for i in range(len(gradient)):
        if mag==0.0:
            vec[i] = 0.0
        else:
            vec[i] = gradient[i]/mag
    dic['direction'] = vec
    dic['descent_direction'] = [-1*vec[i] for i in range(len(gradient))]

    return dic