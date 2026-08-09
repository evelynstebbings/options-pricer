import math
from scipy.stats import norm
from optionsPricer.instruments.base import Option, OptionType
from optionsPricer.engines.protocol import PricingEngine

class BlackScholesEngine(PricingEngine):
	def calculate_price(self, option: Option) -> float:
		return 1.0
	def calculate_delta(self, option: Option) -> float:
		return 1.0
	def calculate_gamma(self, option: Option) -> float:
		return 1.0
	def calculate_vega(self, option: Option) -> float:
		return 1.0
	def calculate_theta(self, option: Option) -> float:
		return 1.0
	def calculate_rho(self, option: Option) -> float:
		return 1.0
