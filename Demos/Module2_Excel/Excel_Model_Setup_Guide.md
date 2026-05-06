# 🛠️ Excel Model Setup Guide
## Building the IT Investment Scenarios Financial Model

---

## 📋 **Prerequisites**
- Microsoft Excel 2019+ with advanced features
- Understanding of financial modeling concepts
- Basic knowledge of Excel functions and formulas

---

## 🏗️ **Step 1: Create Workbook Structure**

### **1.1 Set Up Worksheets**
Create these worksheets in your Excel file:
- **Dashboard** (main comparison view)
- **Traditional** (baseline scenario)
- **Green** (sustainable scenario)
- **Hybrid** (balanced approach)
- **Comparison** (side-by-side analysis)
- **Assumptions** (input parameters)

### **1.2 Dashboard Layout**
```
┌─────────────────────────────────────────────────────────────────┐
│                IT INFRASTRUCTURE INVESTMENT MODEL               │
├─────────────────────────────────────────────────────────────────┤
│  Scenario Selection: [Dropdown: Traditional/Green/Hybrid]      │
│                                                               │
│  INITIAL INVESTMENT: $XXX,XXX                                │
│  MONTHLY OPERATING: $X,XXX                                   │
│  ENERGY SAVINGS: $X,XXX/month                                │
│  ANNUAL ROI: XX%                                             │
│  PAYBACK PERIOD: X.X years                                   │
├─────────────────────────────────────────────────────────────────┤
│  [Chart: Cumulative Cash Flow Comparison]                    │
│  [Chart: ROI by Scenario]                                    │
│  [Chart: Monthly Cost Breakdown]                             │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 **Step 2: Set Up Assumptions Worksheet**

### **2.1 Input Parameters**
```
A1: Parameter              B1: Value    C1: Units    D1: Notes
A2: Energy Cost            B2: 0.12     C2: $/kWh   D2: Current rate
A3: Energy Inflation       B3: 0.03    C3: %/year  D3: Annual increase
A4: Discount Rate          B4: 0.08    C4: %/year  D4: Cost of capital
A5: Project Life           B5: 10      C5: years   D5: Analysis period
A6: Tax Rate               B6: 0.25    C6: %       D6: Corporate tax rate
A7: Maintenance Growth     B7: 0.02    C7: %/year  D7: Annual increase
```

### **2.2 Scenario-Specific Assumptions**
```
A9: Traditional Scenario
A10: Initial Investment    B10: 150000 C10: $      D10: Standard equipment
A11: Monthly Energy        B11: 8500   C11: $      D11: Current usage
A12: Monthly Maintenance   B12: 2000   C12: $      D12: Regular service
A13: Efficiency Rating     B13: 0.70   C13: %      D13: Standard efficiency

A15: Green Scenario
A16: Initial Investment    B16: 220000 C16: $      D16: Premium equipment
A17: Monthly Energy        B17: 5200   C17: $      D17: Reduced usage
A18: Monthly Maintenance   B18: 1500   C18: $      D18: Less service needed
A19: Efficiency Rating     B19: 0.90   C19: %      D19: High efficiency

A21: Hybrid Scenario
A22: Initial Investment    B22: 185000 C22: $      D22: Mixed approach
A23: Monthly Energy        B23: 6800   C23: $      D23: Moderate usage
A24: Monthly Maintenance   B24: 1750   C24: $      D24: Balanced service
A25: Efficiency Rating     B25: 0.80   C25: %      D25: Medium efficiency
```

---

## 💰 **Step 3: Build Financial Models**

### **3.1 Traditional Scenario Worksheet**
```
A1: Year    B1: Initial   C1: Energy   D1: Maint.   E1: Total     F1: Cumulative
A2: 0       B2: -150000   C2: 0        D2: 0        E2: -150000   F2: -150000
A3: 1       B3: 0         C3: 102000   D3: 24000    E3: 126000   F3: -276000
A4: 2       B4: 0         C4: 105060   D4: 24480    E4: 129540   F4: -405540
A5: 3       B5: 0         C5: 108212   D5: 24970    E5: 133182   F5: -538722
```

**Formulas:**
- **Energy Cost:** `=Assumptions!$B$2 * (1 + Assumptions!$B$3)^(A3-1) * 12`
- **Maintenance:** `=Assumptions!$B$12 * (1 + Assumptions!$B$7)^(A3-1) * 12`
- **Total:** `=B3+C3+D3`
- **Cumulative:** `=F2+E3`

### **3.2 Green Scenario Worksheet**
```
A1: Year    B1: Initial   C1: Energy   D1: Maint.   E1: Total     F1: Cumulative
A2: 0       B2: -220000   C2: 0        D2: 0        E2: -220000   F2: -220000
A3: 1       B3: 0         C3: 62400    D3: 18000    E3: 80400    F3: -300400
A4: 2       B4: 0         C4: 64272    D4: 18360    E4: 82632    F4: -383032
A5: 3       B5: 0         C5: 66200    D5: 18727    E5: 84927    F5: -467959
```

**Formulas:**
- **Energy Cost:** `=Assumptions!$B$17 * (1 + Assumptions!$B$3)^(A3-1) * 12`
- **Maintenance:** `=Assumptions!$B$18 * (1 + Assumptions!$B$7)^(A3-1) * 12`

### **3.3 Hybrid Scenario Worksheet**
```
A1: Year    B1: Initial   C1: Energy   D1: Maint.   E1: Total     F1: Cumulative
A2: 0       B2: -185000   C2: 0        D2: 0        E2: -185000   F2: -185000
A3: 1       B3: 0         C3: 81600    D3: 21000    E3: 102600   F3: -287600
A4: 2       B4: 0         C4: 84048    D4: 21420    E4: 106090   F4: -394290
A5: 3       B5: 0         C5: 86569    D5: 21848    E5: 108417   F5: -502707
```

---

## 📈 **Step 4: Create Comparison Analysis**

### **4.1 Key Metrics Comparison**
```
A1: Metric              B1: Traditional  C1: Green    D1: Hybrid   E1: Best
A2: Initial Investment  B2: $150,000     C2: $220,000 D2: $185,000 E2: Traditional
A3: 5-Year Total Cost   B3: $XXX,XXX     C3: $XXX,XXX D3: $XXX,XXX E3: [Formula]
A4: 10-Year Total Cost  B4: $XXX,XXX     C4: $XXX,XXX D4: $XXX,XXX E4: [Formula]
A5: ROI (5 years)       B5: XX%          C5: XX%      D5: XX%      E5: [Formula]
A6: ROI (10 years)      B6: XX%          C6: XX%      D6: XX%      E6: [Formula]
A7: Payback Period      B7: X.X years    C7: X.X      D7: X.X      E7: [Formula]
A8: NPV (10 years)      B8: $XXX,XXX     C8: $XXX,XXX D8: $XXX,XXX E8: [Formula]
```

### **4.2 ROI Calculation Formula**
```
ROI = (Total Savings - Initial Investment) / Initial Investment × 100

Where Total Savings = (Traditional Annual Cost - Scenario Annual Cost) × Years
```

### **4.3 Payback Period Formula**
```
Payback Period = Initial Investment / Annual Savings

Where Annual Savings = Traditional Annual Cost - Scenario Annual Cost
```

### **4.4 NPV Calculation Formula**
```
NPV = Initial Investment + Σ(Cash Flow / (1 + Discount Rate)^Year)

Use Excel's NPV function: =NPV(Assumptions!$B$4, Cash_Flow_Range) - Initial_Investment
```

---

## 📊 **Step 5: Create Charts and Visualizations**

### **5.1 Cumulative Costs Chart**
1. **Select Data:** Year column and Cumulative columns from all scenarios
2. **Insert Chart:** Line Chart
3. **Format:**
   - Title: "Cumulative Costs Comparison"
   - X-axis: Years (0-10)
   - Y-axis: Cumulative Costs ($)
   - Colors: Traditional (Blue), Green (Green), Hybrid (Purple)

### **5.2 ROI Comparison Chart**
1. **Select Data:** ROI metrics for 5 and 10 years
2. **Insert Chart:** Clustered Bar Chart
3. **Format:**
   - Title: "ROI Comparison by Scenario and Timeframe"
   - X-axis: Scenarios
   - Y-axis: ROI Percentage
   - Data Labels: Show percentages

### **5.3 Monthly Cost Breakdown Chart**
1. **Select Data:** Monthly operating costs by category
2. **Insert Chart:** Stacked Bar Chart
3. **Format:**
   - Title: "Monthly Operating Costs by Category"
   - X-axis: Scenarios
   - Y-axis: Monthly Cost ($)
   - Stack: Energy, Maintenance, Other

---

## 🔧 **Step 6: Add Interactive Features**

### **6.1 Scenario Manager**
1. **Create Dropdown:** Data Validation list with three scenarios
2. **Link to Dashboard:** Use VLOOKUP or INDEX/MATCH to display selected scenario data
3. **Dynamic Updates:** All charts and metrics update automatically

### **6.2 Sensitivity Analysis**
1. **Data Tables:** Create tables showing how ROI changes with different energy costs
2. **Goal Seek:** Find energy cost threshold where Green scenario becomes profitable
3. **Scenario Analysis:** Compare outcomes under different assumptions

### **6.3 Parameter Controls**
1. **Scroll Bars:** Adjust energy costs, inflation rates, discount rates
2. **Spinners:** Increment/decrement key parameters
3. **Input Validation:** Ensure realistic parameter ranges

---

## 🎨 **Step 7: Visual Design and Formatting**

### **7.1 Color Scheme**
- **Traditional:** Standard blue (#4A90E2)
- **Green:** Success green (#7ED321)
- **Hybrid:** Balanced purple (#9013FE)
- **Positive Values:** Green (#7ED321)
- **Negative Values:** Red (#D0021B)
- **Neutral:** Gray (#9B9B9B)

### **7.2 Conditional Formatting**
- **ROI Values:** Green for >20%, Yellow for 10-20%, Red for <10%
- **Payback Period:** Green for <5 years, Yellow for 5-8 years, Red for >8 years
- **NPV Values:** Green for positive, Red for negative

### **7.3 Professional Layout**
- **Headers:** Calibri Light, 16pt, Bold
- **Subheaders:** Calibri, 14pt, Bold
- **Data:** Consolas, 11pt, Regular
- **Borders:** Light gray (#D3D3D3)
- **Background:** White (#FFFFFF)

---

## ✅ **Step 8: Testing and Validation**

### **8.1 Formula Testing**
- [ ] All calculations produce correct results
- [ ] ROI calculations follow standard financial principles
- [ ] NPV calculations use correct discount rates
- [ ] Payback periods are mathematically accurate

### **8.2 Scenario Testing**
- [ ] Traditional scenario shows highest initial costs
- [ ] Green scenario shows highest ROI over time
- [ ] Hybrid scenario shows balanced approach
- [ ] All scenarios update when parameters change

### **8.3 Chart Testing**
- [ ] Charts update automatically with data changes
- [ ] Color coding is consistent and meaningful
- [ ] Data labels are accurate and readable
- [ ] Print layout is professional

---

## 🚀 **Step 9: Final Features**

### **9.1 Executive Summary**
- **One-page dashboard** with key metrics
- **Clear recommendations** based on analysis
- **Risk factors** and assumptions
- **Next steps** for decision makers

### **9.2 Documentation**
- **Model assumptions** and data sources
- **Calculation methodology** for each metric
- **User instructions** for scenario analysis
- **Maintenance schedule** for updates

---

## 📋 **Quick Reference Checklist**

- [ ] **Structure:** All worksheets created
- [ ] **Assumptions:** Input parameters defined
- [ ] **Models:** Financial calculations complete
- [ ] **Comparison:** Side-by-side analysis ready
- [ ] **Charts:** Visualizations created
- [ ] **Interactivity:** Scenario manager working
- [ ] **Formatting:** Professional appearance
- [ ] **Testing:** All functions verified
- [ ] **Documentation:** User guides complete

---

*Follow this guide to create a comprehensive financial model that clearly demonstrates the ROI benefits of sustainable IT investments.*
