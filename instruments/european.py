from optionsPricer.instruments.base import Option
from optionsPricer.engines.black_scholes import BlackScholesEngine

class EuropeanOption(Option):
	
	# Automatic Engine Assignment
	def __post_init__(self):
		self.engine = BlackScholesEngine()
