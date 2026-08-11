from optionsPricer.instruments.base import OptionType, ExerciseType
from optionsPricer.instruments.european import EuropeanOption
from optionsPricer.engines.black_scholes import BlackScholesEngine

# Instantiate and price
option = EuropeanOption(S=306.47, K=307.50, T=1.0, r=0.0404, sigma=0.2335, option_type=OptionType.CALL, exercise_type=ExerciseType.EUROPEAN)

print(f"Price: {option.price():.4f}")
print(f"Delta: {option.delta():.4f}")
print(f"Gamma: {option.gamma():.4f}")
print(f"Vega: {option.vega():.4f}")
print(f"Theta: {option.theta():.4f}")
print(f"Rho: {option.rho():.4f}")
print(option)

