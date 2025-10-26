import numpy as np
from scipy.stats import norm
from scipy.optimize import newton
from matplotlib import pyplot as plt
from time import time

def black_scholes_price(S, K, t, r, sigma, flag = 'Call', q=0.0):
    d1 = (np.log(S/K) + (r - q + (sigma**2)/2) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    c = S * np.exp(-q*t) * norm.cdf(d1) - K * norm.cdf(d2) * np.exp(-r*t)

    if flag == 'Call': return c
    elif flag == 'Put': 
        return c - S * np.exp(-q*t) + K * np.exp(-r*t)
    

def implied_vol(market_price, S, K , t, r, flag = 'Call', q=0.0):
    # plug in market price and solve for sigma
    func = lambda v: black_scholes_price(S,K,t,r,v, flag=flag, q=q) - market_price # should = 0
    fprime = lambda v: bs_vega(S,K,t,r,v, flag=flag, q=q)
    try:
        return newton(func=func, x0=0.2, fprime=fprime, tol=1e-6)
    except RuntimeError:
        return np.nan

def bs_delta( S, K, t, r, sigma, flag='Call', q=0.0, delta = 0.001):
    fd = black_scholes_price(S + delta,K,t,r,sigma,flag, q=q) - black_scholes_price(S - delta,K,t,r,sigma,flag, q=q)
    return fd/ (2 * delta)

def bs_gamma( S, K, t, r, sigma, flag='Call', q=0.0, delta = 0.001):
    fd = (black_scholes_price(S + delta,K,t,r,sigma,flag, q=q) 
            -2* black_scholes_price(S,K,t,r,sigma,flag, q=q) + black_scholes_price(S - delta,K,t,r,sigma,flag, q=q))
    return fd / delta**2

def bs_theta(S, K, t, r, sigma, flag='Call', q=0.0, delta = 0.001):
    fd = black_scholes_price(S,K,t+delta,r,sigma,flag, q=q) - black_scholes_price(S,K,t-delta,r,sigma,flag, q=q)
    return fd/(2*delta)

def bs_vega(S, K, t, r, sigma, flag='Call', q=0.0, delta = 0.001):
    # This is the analytical vega, which is more stable for the solver.
    d1 = (np.log(S/K) + (r - q + (sigma**2)/2) * t) / (sigma * np.sqrt(t))
    return S * np.exp(-q*t) * norm.pdf(d1) * np.sqrt(t)

def option_greeks( S, K, t, r, sigma, flag='Call', q=0.0):
    # returns BS price and delta, gamma, vega, theta
    greeks = {
        'delta': bs_delta(S, K, t, r, sigma, flag, q=q),
        'gamma': bs_gamma(S, K, t, r, sigma, flag, q=q),
        'theta': bs_theta(S, K, t, r, sigma, flag, q=q),
        'vega': bs_vega(S, K, t, r, sigma, flag, q=q)
    }
    return greeks