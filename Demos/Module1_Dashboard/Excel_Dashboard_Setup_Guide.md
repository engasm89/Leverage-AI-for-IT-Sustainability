# 📊 Excel Dashboard Setup Guide
## Building the Interactive Sustainability Dashboard

**Goal:** Create an Excel version that matches the HTML dashboard exactly, teaching students both data structure and interpretation techniques.

---

## 📋 **Data Values (Matching HTML)**

### **Energy Consumption Data:**
- **IT Department:** 45% - $2,250 monthly
- **Data Center:** 30% - $1,500 monthly  
- **End User Devices:** 25% - $1,250 monthly
- **Total Monthly:** $5,000

### **Carbon Footprint Data:**
- **January:** 2.5 tons (28% above target)
- **June:** 2.0 tons (10% above target)
- **Target:** 1.8 tons
- **Improvement:** 20% reduction in 6 months

### **Cost Savings Data:**
- **Energy Efficiency:** $12,500/month
- **Hardware Optimization:** $8,200/month
- **Process Improvements:** $3,000/month
- **Total Monthly:** $23,700

### **Sustainability Scorecard Data:**
- **Overall Score:** 78/100
- **Energy Efficiency:** 82/100
- **Waste Reduction:** 75/100
- **Innovation:** 80/100
- **Target Overall Score:** 85/100

---

## 🏗️ **Excel Structure (5 Worksheets)**

### **Worksheet 1: Dashboard (Main View)**
**Purpose:** Main dashboard view with all metrics and charts

**Layout:**
```
┌─────────────────────────────────────────────────────────┐
│                    CARVED ROCK FITNESS                  │
│                 IT Sustainability Dashboard             │
├─────────────────────────────────────────────────────────┤
│  Energy Consumption │ Carbon Footprint │ Cost Savings   │
│  [Pie Chart]       │ [Line Chart]     │ [Bar Chart]    │
│  IT: 45%           │ Current: 2.0t    │ Energy: $12.5K │
│  DC: 30%           │ Target: 1.8t     │ Hardware: $8.2K│
│  Devices: 25%      │ Reduction: 20%   │ Total: $23.7K  │
├─────────────────────────────────────────────────────────┤
│                    Sustainability Scorecard             │
│  Overall: 78/100   │ Energy: 82/100   │ Waste: 75/100  │
│  [Gauge Chart]     │ Innovation: 80/100                │
└─────────────────────────────────────────────────────────┘
```

### **Worksheet 2: Data (Raw Data)**
**Purpose:** All raw data that feeds into the dashboard

**Energy Consumption Data (A1:D5):**
```
A1: Department    B1: Energy %    C1: Monthly kWh    D1: Cost
A2: IT            B2: 45%         C2: 4500           D2: $2,250
A3: Data Center   B3: 30%         C3: 3000           D3: $1,500
A4: End Devices   B4: 25%         C4: 2500           D4: $1,250
A5: Total         B5: 100%        C5: 10000          D5: $5,000
```

**Carbon Footprint Data (A7:D13):**
```
A7: Month         B7: CO2 (tons)  C7: Target        D7: Reduction %
A8: Jan           B8: 2.5         C8: 1.8           D8: 28%
A9: Feb           B9: 2.4         C9: 1.8           D9: 25%
A10: Mar          B10: 2.3        C10: 1.8          D10: 22%
A11: Apr          B11: 2.2        C11: 1.8          D11: 18%
A12: May          B12: 2.1        C12: 1.8          D12: 14%
A13: Jun          B13: 2.0        C13: 1.8          D13: 10%
```

**Cost Savings Data (A15:C19):**
```
A15: Category           B15: Monthly Savings    C15: YTD Total
A16: Energy Efficiency  B16: $12,500           C16: $75,000
A17: Hardware Opt.      B17: $8,200            C17: $49,200
A18: Process Improv.    B18: $3,000            C18: $18,000
A19: Total              B19: $23,700           C19: $142,200
```

**Sustainability Scorecard Data (A21:D25):**
```
A21: Metric         B21: Current Score    C21: Target    D21: Status
A22: Overall        B22: 78              C22: 85        D22: 🟡
A23: Energy Eff.    B23: 82              C23: 90        D23: 🟢
A24: Waste Red.     B24: 75              C24: 80        D24: 🟡
A25: Innovation     B25: 80              C25: 85        D25: 🟢
```

### **Worksheet 3: Charts (Visualizations)**
**Purpose:** Individual charts and visualizations

**Energy Consumption Pie Chart:**
- **Data Range:** A1:B4 (Department and Energy %)
- **Chart Type:** Pie Chart
- **Colors:** Red (#e74c3c), Green (#27ae60), Orange (#f39c12)
- **Title:** "Energy Consumption by Department"

**Carbon Footprint Line Chart:**
- **Data Range:** A7:C13 (Month, CO2, Target)
- **Chart Type:** Line Chart
- **Colors:** Current (Blue), Target (Red dashed)
- **Title:** "Carbon Footprint Trend"

**Cost Savings Bar Chart:**
- **Data Range:** A15:B18 (Category, Monthly Savings)
- **Chart Type:** Clustered Bar Chart
- **Colors:** Green (#7ED321) for positive values
- **Title:** "Monthly Cost Savings by Category"

**Sustainability Scorecard Gauge:**
- **Data Range:** A21:B25 (Metric, Current Score)
- **Chart Type:** Doughnut Chart
- **Colors:** Red (0-60), Yellow (61-80), Green (81-100)
- **Title:** "Sustainability Scorecard"

### **Worksheet 4: Calculations (Formulas)**
**Purpose:** All formulas and conditional formatting

**Dynamic Updates:**
```
Dashboard!B2: =Data!B2&"%"
Dashboard!C2: =Data!C2&" kWh"
Dashboard!D2: =Data!D2&""
```

**Conditional Formatting Rules:**
- **Energy Consumption:** Color-code based on percentages
- **Carbon Footprint:** Green for below target, red for above
- **Cost Savings:** Green for positive values
- **Scorecard:** Red/Yellow/Green based on score ranges

**Data Validation:**
- **Dropdown lists** for department selection
- **Date pickers** for time period selection
- **Input restrictions** for realistic values

### **Worksheet 5: Design Guide (Teaching)**
**Purpose:** Teaching principles and color coding

**Color Coding Principles:**
```
A1: Color Coding Principles
A2: Red = High Priority/Concern Areas (Energy Consumption)
A3: Green = Positive Progress/Environmental Focus (Carbon Footprint)
A4: Orange = Business Value/Financial Benefits (Cost Savings)
A5: Blue = Neutral/Informational (General Data)
```

**Three-Question Framework:**
```
A7: Three-Question Framework
A8: 1. Where's the energy going? (Priority Identification)
A9: 2. Are you improving? (Trend Analysis)
A10: 3. What's the business impact? (ROI Evaluation)
```

**Interpretation Tips:**
```
A12: Interpretation Tips
A13: • Look for the biggest opportunity first (IT at 45%)
A14: • Compare current to target (2.0 vs 1.8 tons)
A15: • Calculate ROI and payback period ($23,700 monthly)
A16: • Focus on lowest scores first (Waste Reduction at 75)
A17: • Always ask: What would you do about it?
```

---

## 🎨 **Visual Design Elements**

### **Color Scheme (Matching HTML):**
- **Red (#e74c3c):** High priority/concern areas
- **Green (#27ae60):** Positive progress/environmental focus
- **Orange (#f39c12):** Business value/financial benefits
- **Blue (#3498db):** Neutral/informational

### **Typography:**
- **Headers:** Calibri Light, 16pt, Bold
- **Subheaders:** Calibri, 14pt, Bold
- **Body Text:** Calibri, 11pt, Regular
- **Numbers:** Consolas, 11pt, Bold

### **Layout Elements:**
- **Borders:** Light gray (#D3D3D3)
- **Shadows:** Subtle drop shadows on charts
- **Spacing:** Consistent 10px margins
- **Alignment:** Center-aligned headers, left-aligned data

---

## 🧮 **Formulas and Calculations**

### **Energy Consumption Calculations:**
```
B2: =4500/10000 (45%)
B3: =3000/10000 (30%)
B4: =2500/10000 (25%)
B5: =SUM(B2:B4) (100%)
```

### **Carbon Footprint Calculations:**
```
D8: =((B8-C8)/C8)*100 (28% above target)
D13: =((B8-B13)/B8)*100 (20% reduction)
```

### **Cost Savings Calculations:**
```
C16: =B16*6 (YTD: $75,000)
C17: =B17*6 (YTD: $49,200)
C18: =B18*6 (YTD: $18,000)
C19: =SUM(C16:C18) (Total YTD: $142,200)
```

### **ROI Calculations:**
```
ROI: =($23,700*12)/$50,000 (5.7x annual return)
Payback Period: =$50,000/$23,700 (2.1 months)
```

---

## 🔧 **Interactive Features**

### **Conditional Formatting:**
- **Energy Consumption:** Red for >40%, Yellow for 30-40%, Green for <30%
- **Carbon Footprint:** Red for above target, Green for below target
- **Cost Savings:** Green for positive values, Red for negative
- **Scorecard:** Red (0-60), Yellow (61-80), Green (81-100)

### **Data Validation:**
- **Department Dropdown:** IT Department, Data Center, End User Devices
- **Date Range:** January through June
- **Score Range:** 0-100

### **Dynamic Ranges:**
- **Charts update automatically** when data changes
- **Formulas recalculate** in real-time
- **Conditional formatting** adjusts based on values

---

## 📊 **Teaching Integration**

### **How to Use with HTML Dashboard:**
1. **Show HTML version first** - Interactive teaching experience
2. **Open Excel version** - Hands-on data manipulation
3. **Compare values** - Ensure consistency between versions
4. **Practice interpretation** - Use same framework in both

### **Learning Objectives:**
- **Data Structure:** Understand how data is organized
- **Visualization:** Learn chart types and when to use them
- **Analysis:** Practice interpretation techniques
- **Decision Making:** Apply strategic thinking framework

### **Key Teaching Points:**
- **Color Coding:** Red = stop and fix, Green = keep going, Orange = pays bills
- **Three Questions:** Where's energy going? Are you improving? What's business impact?
- **Critical Thinking:** Always ask "What would you do about it?"
- **Strategic Planning:** Use data to make decisions, not just display information

---

## ✅ **Validation Checklist**

### **Data Consistency:**
- [ ] All values match HTML dashboard exactly
- [ ] Formulas calculate correctly
- [ ] Charts display proper data
- [ ] Conditional formatting works

### **Teaching Elements:**
- [ ] Design guide explains color coding
- [ ] Three-question framework is clear
- [ ] Interpretation tips are included
- [ ] Critical thinking questions are present

### **Interactive Features:**
- [ ] Conditional formatting changes with data
- [ ] Charts update automatically
- [ ] Data validation prevents errors
- [ ] Dynamic ranges work properly

---

**This Excel dashboard provides students with a hands-on tool to learn both data structure and interpretation techniques, perfectly complementing the interactive HTML dashboard!** 🚀
