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
    # Your code here
    gradient = np.array(gradient)
    magnitude = np.linalg.norm(gradient)
    if magnitude == 0:
        direction = np.zeros_like(gradient)
        decent = np.zeros_like(gradient)

    else:
        direction = gradient / magnitude
        decent = -direction
    return {
        "magnitude": magnitude,
        "direction": direction.tolist(),
        "descent_direction": decent.tolist()
    } 
    pass