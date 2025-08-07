# SBA Debt Model Simulator - Bloomberg-Style Frontend
## Interactive Financial Analysis Dashboard

### 🎯 Project Overview
Create a sophisticated Bloomberg Terminal-inspired web application for SBA acquisition financial modeling with real-time parameter adjustment and professional visualization.

---

## 🏗️ Technical Architecture

### Frontend Stack
- **Framework**: React 18 with TypeScript
- **Styling**: Tailwind CSS + Custom Bloomberg-inspired components
- **Charts**: Recharts or D3.js for professional financial visualizations
- **State Management**: Zustand for parameter management
- **UI Components**: Headless UI + Custom Bloomberg-style components

### Backend/API
- **API**: FastAPI (Python) serving the debt_model.py calculations
- **WebSocket**: Real-time updates for parameter changes
- **Data Format**: JSON responses from `export_to_dict()` function

### Deployment
- **Frontend**: Vercel or Netlify
- **Backend**: Railway, Render, or AWS Lambda
- **Container**: Docker for consistent deployment

---

## 🎨 UI/UX Design - Bloomberg Terminal Aesthetic

### Color Scheme
```css
/* Bloomberg Terminal Colors */
:root {
  --bloomberg-black: #000000;
  --bloomberg-amber: #FF6600;
  --bloomberg-blue: #00AAFF;
  --bloomberg-green: #00FF00;
  --bloomberg-red: #FF0000;
  --bloomberg-yellow: #FFFF00;
  --bloomberg-gray: #404040;
  --text-primary: #FFFFFF;
  --text-secondary: #CCCCCC;
  --border-color: #404040;
}
```

### Typography
- **Primary Font**: `'Courier New', monospace` (Bloomberg terminal style)
- **Secondary Font**: `'Inter', sans-serif` (for modern readability)
- **Headers**: Bold, uppercase, amber accent

### Layout Structure
```
┌─────────────────────────────────────────────────────────────┐
│ BLOOMBERG   SBA ACQUISITION ANALYZER    [LIVE] [SAVE] [LOAD] │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─PARAMETERS────┐  ┌─FORECAST CHART──────────────────────┐  │
│  │ Deal Structure │  │                                   │  │
│  │ □ Price: $700K │  │  Revenue/EBITDA Projection        │  │
│  │ □ Equity: 20%  │  │  ┌────────────────────────────┐    │  │
│  │ □ SBA: 80%     │  │  │         📈                │    │  │
│  │ □ Seller: 0%   │  │  │                            │    │  │
│  │                │  │  │                            │    │  │
│  │ Growth Params  │  │  │                            │    │  │
│  │ □ Rev Growth   │  │  │                            │    │  │
│  │ □ EBITDA %     │  │  │                            │    │  │
│  │ □ Discount %   │  │  └────────────────────────────┘    │  │
│  │                │  └─────────────────────────────────────┘  │
│  └────────────────┘                                          │
│                                                             │
│  ┌─METRICS GRID──────────────────────────────────────────┐  │
│  │ ENTERPRISE VALUE    EQUITY IRR    MIN DSCR    PAYBACK │  │
│  │    $728,680          8.5%         1.64x      7.2 yrs │  │
│  │                                                       │  │
│  │ VALUE CREATION     EBITDA MULT    EQUITY REQ   BALLOON│  │
│  │    +$28,680          5.2x         $140,000     $0    │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌─CASH FLOW ANALYSIS─┐  ┌─DSCR BY YEAR─┐  ┌─SCENARIOS───┐  │
│  │                    │  │              │  │ □ Base      │  │
│  │ Annual FCF Chart   │  │ DSCR Safety  │  │ □ Optimistic│  │
│  │ ┌────────────────┐ │  │ Threshold    │  │ □ Pessimist │  │
│  │ │     📊         │ │  │ ┌──────────┐ │  │ □ Stress    │  │
│  │ │                │ │  │ │    📊    │ │  │             │  │
│  │ │                │ │  │ │          │ │  │ [Run Sens.] │  │
│  │ └────────────────┘ │  │ └──────────┘ │  │ Analysis    │  │
│  └────────────────────┘  └──────────────┘  └─────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔧 Core Features & Components

### 1. Parameter Control Panel
```typescript
interface ParameterControls {
  dealStructure: {
    purchasePrice: number;      // Slider: $400K - $1M
    equityPercentage: number;   // Slider: 10% - 50%
    sbaPercentage: number;      // Auto-calculated
    sellerPercentage: number;   // Slider: 0% - 40%
  };
  
  financialAssumptions: {
    revenueGrowthRate: number;   // Slider: -5% - 15%
    futureEbitdaMargin: number;  // Slider: 5% - 20%
    discountRate: number;        // Slider: 10% - 25%
    taxRate: number;            // Slider: 15% - 40%
  };
  
  loanTerms: {
    sbaInterestRate: number;     // Slider: 8% - 15%
    sbaTermYears: number;        // Dropdown: 7, 10, 25
    sellerRate: number;          // Slider: 5% - 12%
    sellerTermYears: number;     // Dropdown: 3, 5, 7, 10
    sellerStructure: string;     // Radio: Amortizing, IO+Balloon, etc.
  };
}
```

### 2. Real-Time Visualization Charts

#### A. Revenue & EBITDA Forecast
- **Type**: Line chart with dual Y-axis
- **Data**: Historical (3 years) + Forecast (10 years)
- **Colors**: Blue for Revenue, Green for EBITDA
- **Interactive**: Hover for exact values, zoom functionality

#### B. Cash Flow Waterfall
- **Type**: Waterfall chart
- **Shows**: EBITDA → CapEx → Tax → Working Capital → Free Cash Flow
- **Colors**: Green for positive, Red for negative

#### C. DSCR Safety Chart
- **Type**: Column chart with threshold line
- **Data**: DSCR by year with 1.25x safety line
- **Colors**: Green (safe), Yellow (warning), Red (danger)

#### D. Equity Cash Flow Timeline
- **Type**: Area chart
- **Data**: Annual equity cash flows + cumulative
- **Shows**: Payback period clearly marked

### 3. Key Metrics Dashboard
Bloomberg-style ticker display with real-time updates:
```
┌─LIVE METRICS─────────────────────────────────────────────┐
│ EVR: $728,680 ▲ $1,234 │ IRR: 8.5% ▼ -0.2% │ DSCR: 1.64x ▲│
│ VAL: +$28,680           │ PAY: 7.2y          │ MULT: 5.2x   │
└─────────────────────────────────────────────────────────────┘
```

### 4. Scenario Analysis Panel
- **Quick Scenarios**: Base, Optimistic, Pessimistic, Stress Test
- **Sensitivity Analysis**: 
  - Purchase Price sensitivity (heat map)
  - EBITDA Margin sensitivity (heat map)
- **Comparison Table**: Side-by-side scenario results

### 5. Historical Data Display
- **Chart**: Historical performance with trend lines
- **Table**: Clean financial statements (2022-2025)
- **Annotations**: Key events and outliers explained

---

## 🚀 Implementation Roadmap

### Phase 1: Core Infrastructure (Week 1-2)
- [ ] Set up React + TypeScript + Tailwind
- [ ] Create FastAPI backend with debt_model.py integration
- [ ] Design Bloomberg color scheme and typography
- [ ] Build basic layout structure
- [ ] Implement WebSocket connection for real-time updates

### Phase 2: Parameter Controls (Week 3)
- [ ] Build parameter control components
- [ ] Implement slider and input validation
- [ ] Add parameter presets/favorites
- [ ] Real-time parameter synchronization
- [ ] Parameter constraint logic (percentages sum to 100%)

### Phase 3: Core Visualizations (Week 4-5)
- [ ] Revenue/EBITDA forecast chart
- [ ] Key metrics dashboard
- [ ] DSCR safety visualization
- [ ] Cash flow timeline chart
- [ ] Historical data display

### Phase 4: Advanced Features (Week 6)
- [ ] Scenario comparison interface
- [ ] Sensitivity analysis heat maps
- [ ] Export functionality (PDF reports)
- [ ] Save/load parameter sets
- [ ] Bloomberg-style keyboard shortcuts

### Phase 5: Polish & Deploy (Week 7)
- [ ] Responsive design optimization
- [ ] Performance optimization
- [ ] Error handling and loading states
- [ ] User onboarding/help system
- [ ] Production deployment

---

## 📊 Data Flow Architecture

```
┌─Frontend (React)─┐    ┌─API (FastAPI)─┐    ┌─Core Model─┐
│                  │    │               │    │           │
│ Parameter Change │───▶│ WebSocket     │───▶│ debt_model │
│                  │    │ Handler       │    │ .py       │
│                  │    │               │    │           │
│ Chart Update     │◄───│ JSON Response │◄───│ Results   │
│                  │    │               │    │           │
└──────────────────┘    └───────────────┘    └───────────┘

Flow:
1. User adjusts parameter → WebSocket message
2. FastAPI receives → Creates ModelSettings
3. FinancialModel.run_analysis() → InvestmentAnalysis
4. export_to_dict() → JSON response
5. Frontend updates all visualizations
```

---

## 🎯 Key User Interactions

### Real-Time Parameter Adjustment
- **Sliders**: Smooth drag with live preview
- **Validation**: Red borders for invalid ranges
- **Constraints**: Auto-adjust related parameters
- **Presets**: Quick scenario buttons

### Professional Data Exploration
- **Drill-Down**: Click metrics to see detailed breakdown
- **Tooltips**: Hover for calculation explanations  
- **Keyboard**: Bloomberg-style shortcuts (F1-F12)
- **Export**: One-click professional PDF reports

### Scenario Comparison
- **Side-by-Side**: Compare up to 4 scenarios
- **Highlight Changes**: Show parameter differences
- **Risk Assessment**: Color-coded risk indicators
- **Share**: Shareable URLs for specific scenarios

---

## 🛠️ Technical Implementation Details

### React Component Structure
```
src/
├── components/
│   ├── charts/
│   │   ├── RevenueChart.tsx
│   │   ├── DSCRChart.tsx
│   │   └── CashFlowChart.tsx
│   ├── controls/
│   │   ├── ParameterPanel.tsx
│   │   ├── SliderControl.tsx
│   │   └── ScenarioSelector.tsx
│   ├── dashboard/
│   │   ├── MetricsTicker.tsx
│   │   ├── KeyMetrics.tsx
│   │   └── RiskIndicators.tsx
│   └── layout/
│       ├── Header.tsx
│       ├── Sidebar.tsx
│       └── MainContent.tsx
├── hooks/
│   ├── useModel.ts
│   ├── useWebSocket.ts
│   └── useScenarios.ts
├── stores/
│   └── modelStore.ts
└── utils/
    ├── formatting.ts
    ├── calculations.ts
    └── constants.ts
```

### WebSocket API Endpoints
```python
# FastAPI WebSocket endpoints
@app.websocket("/ws/model")
async def websocket_model_updates()

@app.post("/api/analyze")
async def run_analysis(settings: ModelSettings)

@app.post("/api/scenarios")
async def run_scenarios(scenarios: List[dict])

@app.get("/api/sensitivity/{parameter}")
async def sensitivity_analysis(parameter: str, range_params: dict)
```

---

## 🎨 Visual Style Guide

### Bloomberg Terminal Aesthetic
- **Background**: Pure black (#000000)
- **Text**: White/amber on black
- **Accent Colors**: Bright amber (#FF6600) for highlights
- **Data Colors**: Green (positive), Red (negative), Blue (neutral)
- **Typography**: Monospace for data, Sans-serif for labels
- **Borders**: Subtle gray lines (#404040)
- **Charts**: Clean, high-contrast, professional
- **Animation**: Subtle, functional (no distracting effects)

### Responsive Behavior
- **Desktop**: Full multi-panel layout
- **Tablet**: Collapsible sidebar, stacked panels
- **Mobile**: Single-panel navigation, essential metrics only

This plan creates a professional, Bloomberg Terminal-inspired interface that provides powerful financial analysis capabilities with an intuitive, parameter-driven workflow.