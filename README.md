# SBA Debt Model Simulator

> A sophisticated Bloomberg Terminal-inspired web application for SBA acquisition financial modeling with real-time parameter adjustment and professional visualization.

## 🎯 Overview

Interactive financial analysis dashboard for evaluating SBA 7(a) loan acquisitions with seller financing options. Features real-time parameter adjustment, scenario analysis, and professional-grade visualizations.

## 🏗️ Architecture

- **Backend**: Python with FastAPI serving financial calculations
- **Frontend**: React + TypeScript with Bloomberg Terminal styling
- **Visualization**: Professional charts and real-time metrics
- **API**: WebSocket integration for live parameter updates

## 📊 Key Features

- **Real-time Analysis**: Instant calculation updates as parameters change
- **Bloomberg Styling**: Professional dark theme with amber accents
- **Interactive Charts**: Revenue forecasts, DSCR analysis, cash flow projections
- **Scenario Testing**: Compare base, optimistic, pessimistic, and stress scenarios
- **Sensitivity Analysis**: Purchase price and EBITDA margin sensitivity heat maps
- **Export Capabilities**: Professional PDF reports and data export

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/Timmy0010/debt_model_simulator.git
cd debt_model_simulator

# Run the financial model
python debt_model.py
```

## 📁 Project Structure

```
debt_model_simulator/
├── debt_model.py          # Core financial modeling engine
├── plan.md               # Detailed implementation roadmap
├── README.md             # Project documentation
└── .gitignore           # Git ignore patterns
```

## 🎨 Design Philosophy

Inspired by Bloomberg Terminal's professional aesthetic:
- **High contrast**: Black background with bright text
- **Data-driven**: Numbers and charts take center stage  
- **Functional**: Every element serves a purpose
- **Responsive**: Clean presentation across devices

## 📈 Financial Model Features

The core `debt_model.py` includes:

- **Historical Analysis**: Clean 2022-2025 performance data
- **DCF Valuation**: 10-year discounted cash flow projections
- **Debt Structure**: SBA 7(a) + seller financing options
- **Risk Analysis**: DSCR coverage and sensitivity testing
- **Return Metrics**: IRR, payback period, value creation

## 🛠️ Development Roadmap

See `plan.md` for detailed 7-week implementation plan covering:

1. **Core Infrastructure** - React + FastAPI setup
2. **Parameter Controls** - Real-time sliders and inputs
3. **Core Visualizations** - Charts and metrics dashboard
4. **Advanced Features** - Scenarios and sensitivity analysis
5. **Polish & Deploy** - Production-ready application

## 🤝 Contributing

This is a financial modeling tool for SBA acquisition analysis. Contributions welcome for:

- Enhanced visualizations
- Additional scenario types
- Performance optimizations
- UI/UX improvements

## 📄 License

Private project - All rights reserved.

---

**Status**: 🚧 In Development | **Next**: Frontend Implementation Phase 1