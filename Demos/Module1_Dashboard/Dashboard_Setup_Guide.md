# 🛠️ Dashboard Setup Guide
## Building the Carved Rock Fitness IT Sustainability Dashboard

**Two Versions Available:**
- **HTML Version:** Interactive teaching dashboard with click-to-learn functionality
- **Excel Version:** Hands-on data manipulation and chart creation

---

## 📋 **Prerequisites**
- Microsoft Excel 2019+ or Google Sheets
- Basic knowledge of Excel charts and formulas
- Web browser for HTML version
- Sample data ready for input

---

## 🏗️ **Step 1: Create Dashboard Structure**

### **1.1 Set Up Worksheets**
Create these worksheets in your Excel file:
- **Dashboard** (main view)
- **Data** (raw data)
- **Charts** (chart objects)
- **Calculations** (formulas and metrics)

### **1.2 Dashboard Layout**
```
┌─────────────────────────────────────────────────────────────────┐
│                    CARVED ROCK FITNESS                          │
│                 IT Sustainability Dashboard                     │
│                    [Company Logo Placeholder]                  │
├─────────────────────────────────────────────────────────────────┤
│  📊 Energy Consumption │ 🌱 Carbon Footprint │ 💰 Cost Savings   │
│  [Pie Chart]          │ [Line Chart]        │ [Bar Chart]       │
│  IT: 45%              │ Current: 2.3t       │ Energy: $12.5K    │
│  DC: 30%              │ Target: 1.8t        │ Hardware: $8.2K   │
│  Devices: 25%         │ Reduction: 22%      │ Total: $20.7K     │
├─────────────────────────────────────────────────────────────────┤
│                    🎯 Sustainability Scorecard                 │
│  Overall: 78/100      │ Energy: 82/100      │ Waste: 75/100     │
│  [Gauge Chart]        │ Innovation: 80/100  │                   │
├─────────────────────────────────────────────────────────────────┤
│  📅 Last Updated: [TODAY()] │ 🔄 Refresh Data: [Button]        │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 **Step 2: Set Up Data Worksheet**

### **2.1 Energy Consumption Data**
```
A1: Department    B1: Energy %    C1: Monthly kWh    D1: Cost
A2: IT            B2: 45%         C2: 4500           D2: $2,250
A3: Data Center   B3: 30%         C3: 3000           D3: $1,500
A4: End Devices   B4: 25%         C4: 2500           D4: $1,250
A5: Total         B5: 100%        C5: 10000          D5: $5,000
```

### **2.2 Carbon Footprint Data**
```
A7: Month         B7: CO2 (tons)  C7: Target        D7: Reduction %
A8: Jan           B8: 2.5         C8: 1.8           D8: 28%
A9: Feb           B9: 2.4         C9: 1.8           D9: 25%
A10: Mar          B10: 2.3        C10: 1.8          D10: 22%
A11: Apr          B11: 2.2        C11: 1.8          D11: 18%
A12: May          B12: 2.1        C12: 1.8          D12: 14%
A13: Jun          B13: 2.0        C13: 1.8          D13: 10%
```

### **2.3 Cost Savings Data**
```
A15: Category           B15: Monthly Savings    C15: YTD Total
A16: Energy Efficiency  B16: $12,500           C16: $75,000
A17: Hardware Opt.      B17: $8,200            C17: $49,200
A18: Process Improv.    B18: $3,000            C18: $18,000
A19: Total              B19: $23,700           C19: $142,200
```

### **2.4 Sustainability Scorecard Data**
```
A21: Metric         B21: Current Score    C21: Target    D21: Status
A22: Overall        B22: 78              C22: 85        D22: 🟡
A23: Energy Eff.    B23: 82              C23: 90        D23: 🟢
A24: Waste Red.     B24: 75              C24: 80        D24: 🟡
A25: Innovation     B25: 80              C25: 85        D25: 🟢
A26: Compliance     B26: 85              C26: 90        D26: 🟢
```

---

## 📈 **Step 3: Create Charts**

### **3.1 Energy Consumption Pie Chart**
1. **Select Data:** A1:B4 (Department and Energy %)
2. **Insert Chart:** Pie Chart
3. **Format:**
   - Title: "Energy Consumption by Department"
   - Colors: Blue (#2E86AB), Green (#A23B72), Orange (#F18F01)
   - Data Labels: Show percentages and values

### **3.2 Carbon Footprint Line Chart**
1. **Select Data:** A7:C13 (Month, CO2, Target)
2. **Insert Chart:** Line Chart
3. **Format:**
   - Title: "Carbon Footprint Trend"
   - Primary Axis: CO2 (tons)
   - Secondary Axis: Target line
   - Colors: Current (Blue), Target (Red dashed)

### **3.3 Cost Savings Bar Chart**
1. **Select Data:** A15:B18 (Category, Monthly Savings)
2. **Insert Chart:** Clustered Bar Chart
3. **Format:**
   - Title: "Monthly Cost Savings by Category"
   - Colors: Green (#7ED321) for positive values
   - Data Labels: Show dollar amounts

### **3.4 Sustainability Scorecard Gauge**
1. **Create Gauge Chart:**
   - Use Doughnut Chart
   - Set up three segments: Red (0-60), Yellow (61-80), Green (81-100)
   - Center: Overall score (78/100)

---

## 🧮 **Step 4: Add Formulas and Calculations**

### **4.1 Dynamic Updates**
```
Dashboard!B2: =Data!B2&"%"
Dashboard!C2: =Data!C2&" kWh"
Dashboard!D2: =Data!D2&""
```

### **4.2 Conditional Formatting**
- **Energy Consumption:** Color-code based on percentages
- **Carbon Footprint:** Green for below target, red for above
- **Cost Savings:** Green for positive values
- **Scorecard:** Red/Yellow/Green based on score ranges

### **4.3 Data Validation**
- **Dropdown lists** for department selection
- **Date pickers** for time period selection
- **Input restrictions** for realistic values

---

## 🎨 **Step 5: Visual Design**

### **5.1 Color Scheme**
- **Primary Blue:** #2E86AB
- **Success Green:** #A23B72
- **Warning Orange:** #F18F01
- **Alert Red:** #C73E1D
- **Background:** #F8F9FA

### **5.2 Typography**
- **Headers:** Calibri Light, 16pt, Bold
- **Subheaders:** Calibri, 14pt, Bold
- **Body Text:** Calibri, 11pt, Regular
- **Numbers:** Consolas, 11pt, Bold

### **5.3 Layout Elements**
- **Borders:** Light gray (#D3D3D3)
- **Shadows:** Subtle drop shadows on charts
- **Spacing:** Consistent 10px margins
- **Alignment:** Center-aligned headers, left-aligned data

---

## 🔧 **Step 6: Interactive Features**

### **6.1 Filtering**
- **Department Filter:** Dropdown to show specific departments
- **Date Range:** Slider or date picker for time periods
- **Metric Focus:** Toggle between different sustainability metrics

### **6.2 Data Refresh**
- **Refresh Button:** Updates all data and charts
- **Auto-refresh:** Every 5 minutes (optional)
- **Manual Update:** Click to refresh from data source

### **6.3 Drill-down Capability**
- **Click on charts** to see detailed breakdowns
- **Hover effects** for additional information
- **Linked worksheets** for detailed analysis

---

## 📱 **Step 7: Responsive Design**

### **7.1 Print Optimization**
- **Page Setup:** Landscape orientation
- **Margins:** 0.5" all around
- **Scaling:** Fit to page width
- **Headers/Footers:** Company name and date

### **7.2 Mobile Compatibility**
- **Touch-friendly** buttons and controls
- **Readable text** on small screens
- **Simplified layout** for mobile devices

---

## ✅ **Step 8: Testing and Validation**

### **8.1 Formula Testing**
- [ ] All calculations produce correct results
- [ ] Charts update when data changes
- [ ] Conditional formatting works properly
- [ ] Data validation prevents invalid inputs

### **8.2 Visual Testing**
- [ ] Charts are clear and readable
- [ ] Colors provide good contrast
- [ ] Layout is balanced and professional
- [ ] Print preview looks good

### **8.3 Functionality Testing**
- [ ] Filtering works correctly
- [ ] Refresh button updates data
- [ ] Drill-down features function
- [ ] Mobile view is usable

---

## 🚀 **Step 9: Final Touches**

### **9.1 Professional Polish**
- **Company branding** and logo placement
- **Contact information** for support
- **Version number** and last updated date
- **Instructions** for users

### **9.2 Documentation**
- **User guide** for dashboard operation
- **Data dictionary** explaining metrics
- **Troubleshooting** guide for common issues
- **Maintenance** schedule for updates

---

## 📋 **Quick Reference Checklist**

- [ ] **Structure:** All worksheets created
- [ ] **Data:** Sample data entered
- [ ] **Charts:** All visualizations complete
- [ ] **Formulas:** Calculations working
- [ ] **Formatting:** Professional appearance
- [ ] **Interactivity:** Features functional
- [ ] **Testing:** All functions verified
- [ ] **Documentation:** User guides complete

---

---

## 📁 **Available Files**

### **HTML Version (Interactive Teaching):**
- `CarvedRock_Dashboard.html` - Interactive dashboard with click-to-learn functionality
- Teaching tooltips, interpretation panels, and design guides
- Perfect for demonstrating interpretation techniques

### **Excel Version (Hands-on Learning):**
- `CarvedRock_Dashboard_Data.csv` - Raw data for Excel import
- `Excel_Dashboard_Setup_Guide.md` - Complete Excel setup instructions
- Perfect for hands-on data manipulation and chart creation

### **Setup Guides:**
- `Dashboard_Setup_Guide.md` - This file (general setup)
- `Excel_Dashboard_Setup_Guide.md` - Detailed Excel instructions
- `Speaker_Notes.md` - Teaching script and timing

---

## 🎯 **Teaching Integration**

### **Use Both Versions Together:**
1. **Start with HTML version** - Show interactive teaching features
2. **Open Excel version** - Demonstrate hands-on data manipulation
3. **Compare values** - Ensure consistency between versions
4. **Practice interpretation** - Use same framework in both

### **Key Learning Points:**
- **Data Consistency:** Same values in both HTML and Excel versions
- **Design Principles:** Color coding (Red=priority, Green=progress, Orange=business)
- **Three-Question Framework:** Where's energy going? Are you improving? What's business impact?
- **Critical Thinking:** Always ask "What would you do about it?"

---

*Follow this guide step-by-step to create a professional, functional sustainability dashboard for your Pluralsight demo. Use both HTML and Excel versions to provide comprehensive learning experience.*
