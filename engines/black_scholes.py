import math
from scipy.stats import norm
from optionsPricer.instruments.base import Option, OptionType
from optionsPricer.engines.protocol import PricingEngine

class BlackScholesEngine(PricingEngine):
	
	# Price
	def calculate_price(self, option: Option) -> float:
		if option.option_type == OptionType.CALL:
			return norm.cdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))*option.S-(norm.cdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))-(option.sigma*math.sqrt(option.T)))*option.K*math.exp(-option.r*option.T))
		else:
			return norm.cdf(-(1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))-(option.sigma*math.sqrt(option.T)))*option.K*math.exp(-option.r*option.T)-(norm.cdf(-(1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))*option.S)

	# Greeks
	def calculate_delta(self, option: Option) -> float:
		if option.option_type == OptionType.CALL:
			return norm.cdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))
		else:
			return norm.cdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))) - 1
	def calculate_gamma(self, option: Option) -> float:
		return norm.pdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))/(option.S*option.sigma*math.sqrt(option.T))
	def calculate_vega(self, option: Option) -> float:
		return option.S*norm.pdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))*math.sqrt(option.T)/100 # 1 Point Vol Change
	def calculate_theta(self, option: Option) -> float:
		if option.option_type == OptionType.CALL:
			return (-(option.S*norm.pdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))*option.sigma/(2*math.sqrt(option.T)))-option.r*option.K*math.exp(-option.r*option.T)*norm.cdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))-(option.sigma*math.sqrt(option.T))))/365
		else:
			return (-(option.S*norm.pdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T)))*option.sigma/(2*math.sqrt(option.T)))+option.r*option.K*math.exp(-option.r*option.T)*norm.cdf(-((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))-(option.sigma*math.sqrt(option.T)))))/365
	def calculate_rho(self, option: Option) -> float:
		if option.option_type == OptionType.CALL:
			return option.K*option.T*math.exp(-option.r*option.T)*norm.cdf((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))-(option.sigma*math.sqrt(option.T)))/100
		else:
			return -(option.K*option.T*math.exp(-option.r*option.T)*norm.cdf(-((1/(option.sigma*math.sqrt(option.T)))*(math.log(option.S/option.K)+(option.r+(option.sigma**2)/2)*(option.T))-(option.sigma*math.sqrt(option.T))))/100)
		
	# String Representation
	def __repr__(self):
		return "BLACK-SCHOLES"
