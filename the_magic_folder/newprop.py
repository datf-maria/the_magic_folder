import numpy as np 
from collections.abc import Callable

def monte_carlo(
    rng: np.random.Generator,
    function: Callable,
    inputs: list,
    n_samples: int = 10_000,
) -> list:
    """docstring"""

    list_monte_carlo = []

    for i in range(n_samples):

        random_values = []

        # [x, y]

        for variable in inputs:
            # variable ("identifier", 1.0, 0.0)
            if variable[0] == "normal":
                value = rng.normal(variable[1], variable[2])
                random_values.append(value)
            elif variable[0] == "poisson":
                value = rng.poisson(variable[1])
                random_values.append(value)
            elif variable[0] == "empirical":
                value = rng.choice(variable[1])
                random_values.append(value)
            elif variable[0] == "uniform":
                value = rng.uniform(variable[1],variable[2])
                random_values.append(value)
            elif variable[0] == "constant":
                value = np.full(n_samples, constant_number) #returns a list with the length of n_samples consisting of a specific number 
                random_values.append(value)
            else:
                print("Missing", distribution)

        function_value = function(*random_values)
        list_monte_carlo.append(function_value)

    return list_monte_carlo


