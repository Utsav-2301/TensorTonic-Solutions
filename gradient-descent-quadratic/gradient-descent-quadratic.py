def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    # for a specific number of timestemps I need to keep on calculating the gradients
    # at every point, and give the final solution
    # sample function is , f(x) = ax^2 + bx + c
    # its derivative is 2ax+b
    # the gradient descent function is x(t+1) = xt + learning_rate*derivate(f(x))
    # x0 is our starting value
    
    
    for i in range(steps):
        derivative = 2*a*x0+b
        x_updated = x0 - lr*(derivative)
        x0 = x_updated

    return x_updated
    pass
    