#!/usr/bin/env python3
"""
SBA ACQUISITION FINANCIAL MODEL v3.0
====================================

Clean, modular financial model for business acquisitions using SBA 7(a) + seller financing.
Optimized for frontend integration with structured data outputs.

Key improvements:
- Type hints and error handling
- Separated business logic from presentation
- Structured data returns for frontend consumption
- Modular, testable functions
- Removed redundant printing and formatting
"""

from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Tuple, Any
import numpy as np
import numpy_financial as npf
from enum import Enum


class SellerNoteStructure(Enum):
    AMORTIZING = "amortizing"
    INTEREST_ONLY_YEAR1 = "interest_only_year1"
    INTEREST_ONLY_BALLOON = "interest_only_balloon"


@dataclass
class ModelSettings:
    """Configuration parameters for the financial model."""
    
    # Forecasting assumptions
    revenue_growth_rate: float = 0.04
    future_ebitda_margin: float = 0.10
    capex_percentage: float = 0.02
    tax_rate: float = 0.21
    working_capital_pct: float = 0.10
    
    # Valuation assumptions
    discount_rate: float = 0.15
    terminal_growth_rate: float = 0.025
    
    # Deal structure
    purchase_price: float = 700000.0
    equity_percentage: float = 0.20
    sba_percentage: float = 0.80
    seller_percentage: float = 0.0
    
    # Loan terms
    sba_interest_rate: float = 0.1125
    sba_term_years: int = 10
    seller_interest_rate: float = 0.075
    seller_term_years: int = 5
    seller_note_structure: SellerNoteStructure = SellerNoteStructure.INTEREST_ONLY_BALLOON
    
    # Analysis settings
    forecast_years: int = 10
    min_dscr_threshold: float = 1.25

    def __post_init__(self):
        """Validate settings after initialization."""
        total_financing = self.equity_percentage + self.sba_percentage + self.seller_percentage
        if abs(total_financing - 1.0) > 0.001:
            raise ValueError("Financing percentages must sum to 100%")


@dataclass
class HistoricalData:
    """Container for historical financial data."""
    year: int
    total_income: float
    total_cogs: float
    net_ordinary_income: float
    
    @property
    def gross_profit(self) -> float:
        return self.total_income - self.total_cogs
    
    @property
    def gross_margin(self) -> float:
        return self.gross_profit / self.total_income if self.total_income > 0 else 0
    
    @property
    def ebitda(self) -> float:
        return self.net_ordinary_income
    
    @property
    def ebitda_margin(self) -> float:
        return self.ebitda / self.total_income if self.total_income > 0 else 0


@dataclass
class ForecastYear:
    """Container for forecast year data."""
    year: int
    revenue: float
    ebitda: float
    capex: float
    tax: float
    wc_change: float
    free_cash_flow: float
    
    @property
    def ebitda_margin(self) -> float:
        return self.ebitda / self.revenue if self.revenue > 0 else 0


@dataclass
class DCFResults:
    """DCF valuation results."""
    pv_of_fcf: float
    terminal_value: float
    pv_of_terminal: float
    enterprise_value: float


@dataclass
class DebtStructure:
    """Debt financing structure."""
    sba_loan: float
    seller_loan: float
    equity_required: float
    sba_annual_payment: float
    seller_annual_payment: float
    total_debt_service: float
    balloon_payment: float = 0.0


@dataclass
class EquityReturns:
    """Equity return analysis results."""
    equity_invested: float
    equity_irr: float
    payback_years: Optional[float]
    cash_flows: List[float]


@dataclass
class InvestmentAnalysis:
    """Complete investment analysis results."""
    settings: ModelSettings
    historical_data: List[HistoricalData]
    forecast_data: List[ForecastYear]
    dcf_results: DCFResults
    debt_structure: DebtStructure
    equity_returns: EquityReturns
    dscr_by_year: Dict[int, float]
    
    @property
    def min_dscr(self) -> float:
        return min(self.dscr_by_year.values()) if self.dscr_by_year else 0
    
    @property
    def avg_historical_ebitda(self) -> float:
        ebitdas = [h.ebitda for h in self.historical_data if h.year >= 2022]
        return sum(ebitdas) / len(ebitdas) if ebitdas else 0
    
    @property
    def value_creation(self) -> float:
        return self.dcf_results.enterprise_value - self.settings.purchase_price
    
    @property
    def ebitda_multiple(self) -> float:
        avg_ebitda = self.avg_historical_ebitda
        return self.settings.purchase_price / avg_ebitda if avg_ebitda > 0 else 0


class FinancialModel:
    """Main financial modeling class."""
    
    def __init__(self, settings: ModelSettings):
        self.settings = settings
    
    def get_historical_data(self) -> List[HistoricalData]:
        """Load and return clean historical data."""
        data = [
            HistoricalData(2022, 1378320.96, 665914.12, 133408.58),
            HistoricalData(2023, 1344790.23, 695236.45, 5938.53),
            HistoricalData(2024, 1421802.94, 725508.47, 171736.18),
            HistoricalData(2025, 1477173.53, 769908.44, 91636.54)  # Annualized
        ]
        return data
    
    def create_forecast(self, historical_data: List[HistoricalData]) -> List[ForecastYear]:
        """Create financial forecast based on historical data."""
        base_year_data = next(h for h in historical_data if h.year == 2024)
        base_revenue = base_year_data.total_income
        
        forecast = []
        start_year = 2026
        
        for i in range(self.settings.forecast_years):
            year = start_year + i
            
            # Revenue growth
            revenue = base_revenue * ((1 + self.settings.revenue_growth_rate) ** (i + 2))
            
            # EBITDA based on target margin
            ebitda = revenue * self.settings.future_ebitda_margin
            
            # CapEx
            capex = revenue * self.settings.capex_percentage
            
            # Tax
            tax = ebitda * self.settings.tax_rate
            
            # Working capital change
            if i == 0:
                wc_change = (revenue - base_revenue) * self.settings.working_capital_pct
            else:
                prev_revenue = base_revenue * ((1 + self.settings.revenue_growth_rate) ** (i + 1))
                wc_change = (revenue - prev_revenue) * self.settings.working_capital_pct
            
            # Free cash flow
            fcf = ebitda - capex - tax - wc_change
            
            forecast.append(ForecastYear(year, revenue, ebitda, capex, tax, wc_change, fcf))
        
        return forecast
    
    def calculate_dcf_valuation(self, forecast: List[ForecastYear]) -> DCFResults:
        """Calculate DCF valuation."""
        pv_fcf = 0.0
        
        for i, year_data in enumerate(forecast):
            discount_factor = (1 + self.settings.discount_rate) ** (i + 1)
            pv = year_data.free_cash_flow / discount_factor
            pv_fcf += pv
        
        # Terminal value
        terminal_fcf = forecast[-1].free_cash_flow * (1 + self.settings.terminal_growth_rate)
        terminal_value = terminal_fcf / (self.settings.discount_rate - self.settings.terminal_growth_rate)
        
        # Present value of terminal
        years_out = len(forecast)
        pv_terminal = terminal_value / ((1 + self.settings.discount_rate) ** years_out)
        
        enterprise_value = pv_fcf + pv_terminal
        
        return DCFResults(pv_fcf, terminal_value, pv_terminal, enterprise_value)
    
    def calculate_debt_structure(self) -> DebtStructure:
        """Calculate loan amounts and debt service."""
        sba_loan = self.settings.purchase_price * self.settings.sba_percentage
        seller_loan = self.settings.purchase_price * self.settings.seller_percentage
        equity_required = self.settings.purchase_price * self.settings.equity_percentage
        
        # SBA loan payment
        sba_monthly_rate = self.settings.sba_interest_rate / 12
        sba_num_payments = self.settings.sba_term_years * 12
        sba_monthly_payment = npf.pmt(sba_monthly_rate, sba_num_payments, -sba_loan)
        sba_annual_payment = sba_monthly_payment * 12
        
        # Seller note payment
        balloon_payment = 0.0
        annual_interest = seller_loan * self.settings.seller_interest_rate
        
        if self.settings.seller_note_structure == SellerNoteStructure.AMORTIZING:
            seller_monthly_rate = self.settings.seller_interest_rate / 12
            seller_num_payments = self.settings.seller_term_years * 12
            seller_monthly_payment = npf.pmt(seller_monthly_rate, seller_num_payments, -seller_loan)
            seller_annual_payment = seller_monthly_payment * 12
        elif self.settings.seller_note_structure == SellerNoteStructure.INTEREST_ONLY_BALLOON:
            seller_annual_payment = annual_interest
            balloon_payment = seller_loan
        else:  # INTEREST_ONLY_YEAR1
            if self.settings.seller_term_years > 1:
                remaining_years = self.settings.seller_term_years - 1
                seller_monthly_rate = self.settings.seller_interest_rate / 12
                seller_num_payments = remaining_years * 12
                seller_monthly_amort = npf.pmt(seller_monthly_rate, seller_num_payments, -seller_loan)
                seller_annual_amort = seller_monthly_amort * 12
                
                total_payments = annual_interest + (seller_annual_amort * remaining_years)
                seller_annual_payment = total_payments / self.settings.seller_term_years
            else:
                seller_annual_payment = annual_interest
                balloon_payment = seller_loan
        
        total_debt_service = sba_annual_payment + seller_annual_payment
        
        return DebtStructure(
            sba_loan, seller_loan, equity_required,
            sba_annual_payment, seller_annual_payment, total_debt_service, balloon_payment
        )
    
    def calculate_dscr(self, forecast: List[ForecastYear], debt_structure: DebtStructure) -> Dict[int, float]:
        """Calculate debt service coverage ratios."""
        dscr_by_year = {}
        
        for year_data in forecast:
            if debt_structure.total_debt_service > 0:
                dscr = year_data.ebitda / debt_structure.total_debt_service
            else:
                dscr = float('inf')
            dscr_by_year[year_data.year] = dscr
        
        return dscr_by_year
    
    def calculate_equity_returns(self, forecast: List[ForecastYear], 
                               debt_structure: DebtStructure,
                               dcf_results: DCFResults) -> EquityReturns:
        """Calculate equity IRR and payback."""
        equity_cashflows = [-debt_structure.equity_required]
        
        for year_data in forecast:
            equity_cf = year_data.free_cash_flow - debt_structure.total_debt_service
            equity_cashflows.append(equity_cf)
        
        # Add terminal value to final year
        equity_cashflows[-1] += dcf_results.pv_of_terminal
        
        # Calculate IRR
        try:
            irr = npf.irr(equity_cashflows)
            irr_percent = irr * 100 if not np.isnan(irr) else 0
        except:
            irr_percent = 0
        
        # Calculate payback period
        cumulative_cf = np.cumsum(equity_cashflows)
        payback_years = None
        
        for i, cum_cf in enumerate(cumulative_cf[1:], 1):
            if cum_cf > 0:
                prev_cum = cumulative_cf[i-1]
                current_cf = equity_cashflows[i]
                fractional_year = abs(prev_cum) / current_cf if current_cf != 0 else 0
                payback_years = i - 1 + fractional_year
                break
        
        return EquityReturns(debt_structure.equity_required, irr_percent, payback_years, equity_cashflows)
    
    def run_analysis(self) -> InvestmentAnalysis:
        """Run complete investment analysis."""
        historical_data = self.get_historical_data()
        forecast_data = self.create_forecast(historical_data)
        dcf_results = self.calculate_dcf_valuation(forecast_data)
        debt_structure = self.calculate_debt_structure()
        dscr_by_year = self.calculate_dscr(forecast_data, debt_structure)
        equity_returns = self.calculate_equity_returns(forecast_data, debt_structure, dcf_results)
        
        return InvestmentAnalysis(
            self.settings,
            historical_data,
            forecast_data,
            dcf_results,
            debt_structure,
            equity_returns,
            dscr_by_year
        )


class ScenarioAnalyzer:
    """Run scenario analysis and sensitivity tests."""
    
    def __init__(self, base_settings: ModelSettings):
        self.base_settings = base_settings
    
    def run_scenario(self, **kwargs) -> InvestmentAnalysis:
        """Run analysis with modified parameters."""
        settings_dict = asdict(self.base_settings)
        settings_dict.update(kwargs)
        
        # Handle enum conversion
        if 'seller_note_structure' in kwargs:
            if isinstance(kwargs['seller_note_structure'], str):
                settings_dict['seller_note_structure'] = SellerNoteStructure(kwargs['seller_note_structure'])
        
        modified_settings = ModelSettings(**settings_dict)
        model = FinancialModel(modified_settings)
        return model.run_analysis()
    
    def price_sensitivity(self, price_range: Tuple[float, float], steps: int = 9) -> List[InvestmentAnalysis]:
        """Run purchase price sensitivity analysis."""
        min_price, max_price = price_range
        price_step = (max_price - min_price) / (steps - 1)
        
        results = []
        for i in range(steps):
            price = min_price + (i * price_step)
            analysis = self.run_scenario(purchase_price=price)
            results.append(analysis)
        
        return results
    
    def ebitda_sensitivity(self, margin_range: Tuple[float, float], steps: int = 10) -> List[InvestmentAnalysis]:
        """Run EBITDA margin sensitivity analysis."""
        min_margin, max_margin = margin_range
        margin_step = (max_margin - min_margin) / (steps - 1)
        
        results = []
        for i in range(steps):
            margin = min_margin + (i * margin_step)
            analysis = self.run_scenario(future_ebitda_margin=margin)
            results.append(analysis)
        
        return results
    
    def predefined_scenarios(self) -> Dict[str, InvestmentAnalysis]:
        """Run predefined scenarios."""
        scenarios = {
            'base': self.run_scenario(),
            'optimistic': self.run_scenario(
                purchase_price=self.base_settings.purchase_price * 0.85,
                revenue_growth_rate=0.06,
                future_ebitda_margin=0.12,
                sba_interest_rate=0.095,
                discount_rate=0.12
            ),
            'pessimistic': self.run_scenario(
                revenue_growth_rate=0.02,
                future_ebitda_margin=0.07,
                sba_interest_rate=0.13,
                discount_rate=0.18,
                tax_rate=0.35
            ),
            'stress': self.run_scenario(
                revenue_growth_rate=-0.02,
                future_ebitda_margin=0.004,
                sba_interest_rate=0.13,
                discount_rate=0.20
            )
        }
        return scenarios


def export_to_dict(analysis: InvestmentAnalysis) -> Dict[str, Any]:
    """Export analysis results to dictionary for frontend consumption."""
    return {
        'settings': asdict(analysis.settings),
        'historical_data': [asdict(h) for h in analysis.historical_data],
        'forecast_data': [asdict(f) for f in analysis.forecast_data],
        'dcf_results': asdict(analysis.dcf_results),
        'debt_structure': asdict(analysis.debt_structure),
        'equity_returns': asdict(analysis.equity_returns),
        'dscr_by_year': analysis.dscr_by_year,
        'summary_metrics': {
            'min_dscr': analysis.min_dscr,
            'avg_historical_ebitda': analysis.avg_historical_ebitda,
            'value_creation': analysis.value_creation,
            'ebitda_multiple': analysis.ebitda_multiple
        }
    }


def main():
    """Example usage of the financial model."""
    settings = ModelSettings(
        purchase_price=700000,
        equity_percentage=0.20,
        sba_percentage=0.80,
        seller_percentage=0.0
    )
    
    model = FinancialModel(settings)
    analysis = model.run_analysis()
    
    print(f"Enterprise Value: ${analysis.dcf_results.enterprise_value:,.0f}")
    print(f"Value Creation: ${analysis.value_creation:,.0f}")
    print(f"Equity IRR: {analysis.equity_returns.equity_irr:.1f}%")
    print(f"Min DSCR: {analysis.min_dscr:.2f}x")
    
    # Export for frontend
    data = export_to_dict(analysis)
    return data


if __name__ == "__main__":
    main()