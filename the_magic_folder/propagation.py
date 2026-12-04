import numpy as np


rng=np.random.default_rng(42)

def normal(loc:float, scale:float, size:int)->float:
    """This function generates a normal distribution of random numbers"""
    return rng.normal(loc, scale, size)



def monte_carlo(loc, scale, size, f(x)):
    """This function takes the random numbers and apply them to some function"""
    results = []
    for i in range(n_samples):
    samples = samples[i]
    results.append(f(x)) # Calculate an R value for each random pair of (v, theta)

#def add(x,y):
#    return x + y

    
