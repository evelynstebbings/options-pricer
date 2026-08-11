from __future__ import annotations
from enum import Enum
from typing import Optional
from dataclasses import dataclass, field

class OptionType(Enum):
	CALL = 1
	PUT = 2

class ExerciseType(Enum):
	EUROPEAN = 1
	AMERICAN = 2
	ASIAN = 3
	BARRIER = 4

@dataclass
class Option():
	
	# Market Data Attributes
	S: float          # Spot price of underlying
	K: float          # Strike price
	T: float          # Time to maturity (years)
	r: float          # Continuous risk-free interest rate
	sigma: float      # Volatility (annualized)
	
	# Instrument Structure
	option_type: OptionType
	exercise_type: ExerciseType
	
	# Engine Injection
	engine: Optional[PricingEngine] = field(default=None, init=False)
	
	# Post-Initialisation Checks
	def __post_init__(self):
		if self.S <= 0:
			raise ValueError(f"Spot price must be positive, got {self.S}")
		if self.K <= 0:
			raise ValueError(f"Strike price must be positive, got {self.K}")
		if self.T <= 0:
			raise ValueError(f"Time to maturity must be positive, got {self.T}")
		if self.sigma < 0:
			raise ValueError(f"Volatility cannot be negative, got {self.sigma}")
	
	# Intrinsic Value at Expiry
	def payoff(self, spot_at_maturity: float) -> float:
		if self.option_type == OptionType.CALL:
			return max(spot_at_maturity - self.K, 0.0)
		else:
			return max(self.K - spot_at_maturity, 0.0)
			
	# Attach Pricing Engine
	def attach_engine(self, engine: PricingEngine) -> None:
		self.engine = engine
		
	# Price
	def price(self) -> float:
		if self.engine is None:
			raise RuntimeError("No pricing engine attached; call attach_engine() first.")
		return self.engine.calculate_price(self)
	
	# Greeks
	def delta(self) -> float:
		if self.engine is None:
			raise RuntimeError("No pricing engine attached; call attach_engine() first.")
		return self.engine.calculate_delta(self)
	
	def gamma(self) -> float:
		if self.engine is None:
			raise RuntimeError("No pricing engine attached; call attach_engine() first.")
		return self.engine.calculate_gamma(self)
	
	def vega(self) -> float:
		if self.engine is None:
			raise RuntimeError("No pricing engine attached; call attach_engine() first.")
		return self.engine.calculate_vega(self)
	
	def theta(self) -> float:
		if self.engine is None:
			raise RuntimeError("No pricing engine attached; call attach_engine() first.")
		return self.engine.calculate_theta(self)
	
	def rho(self) -> float:
		if self.engine is None:
			raise RuntimeError("No pricing engine attached; call attach_engine() first.")
		return self.engine.calculate_rho(self)
	
	# String Representation
	def __repr__(self) -> str:
		return (f"{self.__class__.__name__}(S={self.S}, K={self.K}, T={self.T}, r={self.r}, σ={self.sigma}, type={self.option_type.name}, exercise={self.exercise_type.name}, engine={self.engine})")

