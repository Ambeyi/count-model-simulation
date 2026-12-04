"""Finite-window Poisson and negative-binomial probability profiles."""
import math


def profile(model, mu, size=None, maximum=40):
    mu=float(mu)
    if not math.isfinite(mu) or not 0<=mu<=1000:
        raise ValueError('Mean must be finite and between 0 and 1000')
    if type(maximum) is not int or not 0<=maximum<=10000:
        raise ValueError('Maximum must be an integer between 0 and 10000')
    if model not in ('poisson','negative_binomial'): raise ValueError('Unknown model')
    if model=='negative_binomial':
        size=float(size)
        if not math.isfinite(size) or not 0.001<=size<=10000:
            raise ValueError('Size must be finite and between 0.001 and 10000')
    probabilities=[]
    for k in range(maximum+1):
        if mu==0: probability=float(k==0)
        elif model=='poisson': probability=math.exp(-mu+k*math.log(mu)-math.lgamma(k+1))
        else:
            logp=(math.lgamma(k+size)-math.lgamma(size)-math.lgamma(k+1)
                -size*math.log1p(mu/size)+k*(math.log(mu)-math.log(size+mu)))
            probability=math.exp(logp)
        probabilities.append(probability)
    mass=math.fsum(probabilities)
    variance=mu if model=='poisson' else mu+mu*mu/size
    summary=dict(model=model,mean=mu,size=size if model=='negative_binomial' else None,
        variance=variance,variance_to_mean=variance/mu if mu else None,
        zero_probability=probabilities[0],maximum=maximum,
        displayed_mass=mass,tail_probability=max(0.0,1.0-mass))
    return probabilities,summary
