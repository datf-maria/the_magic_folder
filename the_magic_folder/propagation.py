import numpy as np
from collections.abc import Callable
import random



rng=np.random.default_rng(42)

def normal(loc:float, scale:float, size:int)->np.ndarray:
    """
    This function generates a normal distribution 

    Arguments:
        loc: the mean as a float
        scale: std as a float
        size: what is the shape of the data
    """
    return rng.normal(loc, scale, size)


def poisson(lam:float, size:int)->float: #lam=mean, size= shape of output
    """
    This function generates a normal distrubution

    Args:
        lam: the mean and is a float
        Size: the shape of the output and can be anything 
    
    Return:
        It returns some random float number corresponding to a number that is poission 
        destrubuted. The amount of generated number depends on what is the size.

    Raises:
    Size: must be greater than 0, otherwise no numbers are generated
    lam: must be equal to or greater than 0. Must be an integer?

    Example:
        poisson(3,[2 3])
        returns poisson [[4 4 5] [171]]
    """
    return rng.poisson(lam, size)


def constant(n_samples, constant_number:float)->float:
    return np.full(n_samples, constant_number) #returns a list with the length of n_samples consisting of a specific number 

def empirical(data:list, k:int)->list:
    return rng.choices(data, k) # picking out random numbers from the data set. 



def calculate(function:Callable, value:tuple)->tuple:
    """This function calculates"""
    return function(*value) # sender tuplen videre, men hvor værdierne er sepereret og ikke bare en lang

def monte_carlo(
        function:Callable[[float],float], distribution:str, n_samples:int= None, 
                lam:float=None, loc:float = None, scale:float = None, constant_number:float = None, data:list=None, size:list=None, k:int=None)->list[float]: # Callable[[float],float] takes a float and returns a float
    """
    This function takes the random numbers and apply them to some function. 
    n_samples is kind of the same number as size but not really
    """
    if distribution == "normal":
        samples = normal(loc, scale, n_samples) #generates ramdom numbers and saves them in sample
    elif distribution == "poisson":
        samples = poisson(lam, n_samples)
    # elif distribution == "constant":
    #     samples = constant(constant_number)
    elif distribution == "empirical":
         samples = empirical(data, k)


    results = []
    for x in samples:
        results.append(calculate(function, x)) 
    return results
    # results = []
    # for x in zip(*samples):
    #      results.append(calculate(function, x)) 
    # return results



### def monte_carlo(function:Callable[[float],float], loc:float, scale:float, n_samples:int)->list[float]: # Callable[[float],float] takes a float and returns a float
###     """
#     This function takes the random numbers and apply them to some function. 
#     n_samples is kind of the same number as size but not really
#     """
#     samples = normal(loc, scale, n_samples) #generates ramdom numbers and saves them in sample
#     results = []
#     for x in samples:
#         results.append(calculate(function, x)) 
#     return results







#tjekker at det virker
def f(x):
    return x**2


# results = monte_carlo(f, normal, 10, 2, 10)

# print(results)
# print(len(results))


# #test of poisson
# poisson = poisson(3, [2, 3])
# print("poisson", poisson)
    

# #test of monte carlo with both poisson and normal
# resultass=monte_carlo(f, normal, loc=10, scale=2, n_samples=7)
# print("this is resultss", resultass)


data_set= [1, 4, 5]
data_test = monte_carlo(f,"empirical", data=data_set, k=10)
print("data_test", data_test)

