import numpy as np
from collections.abc import Callable



rng=np.random.default_rng(42)

def normal(loc:float, scale:float, size:int)->np.ndarray:
    """
    This function generates a normal distribution 

    Arguments:
        loc: the mean as a float
        scale: std as a float
        size: 
    """
    return rng.normal(loc, scale, size)


def poisson(lam:float, size:int)->float: #lam=mean, size= shape of output
    return rng.poisson(lam, size)



def calculate(function:Callable, value:float)->float:
    """This function calculates"""
    return function(value)

def monte_carlo(function:Callable[[float],float], loc:float, scale:float, n_samples:int)->list[float]: # Callable[[float],float] takes a float and returns a float
    """This function takes the random numbers and apply them to some function. n_samples is kind of the same number as size but not really"""
    samples = normal(loc, scale, n_samples) #generates ramdom numbers and saves them in sample
    results = []
    for x in samples:
        results.append(calculate(function, x)) 
    return results

#def add(x,y):
#    return x + y


#tjekker at det virker
def f(x):
    return x**2

results = monte_carlo(f, 10, 2, 10)

print(results)
print(len(results))

    
