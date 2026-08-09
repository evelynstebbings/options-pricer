from optionsPricer.instruments.base import OptionType, ExerciseType
from optionsPricer.instruments.european import EuropeanOption
from optionsPricer.engines.black_scholes import BlackScholesEngine

# Instantiate and price
option = EuropeanOption(
    S=100.0, K=100.0, T=1.0, r=0.05, sigma=0.2,
    option_type=OptionType.CALL, exercise_type=ExerciseType.EUROPEAN
)

engine = BlackScholesEngine()
option.attach_engine(engine)

print(f"Price: {option.price():.4f}")
print(f"Delta: {option.delta():.4f}")

