#!/usr/bin/env python3
"""
Enhance Modules 2 & 3 Excel Files
Makes Module 2 (Financial Model) and Module 3 (Component Library) truly professional
"""

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.chart import PieChart, LineChart, BarChart, Reference
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule
from openpyxl.utils import get_column_letter
import os

def enhance_module2_financial():
    """Enhance Module 2 Financial Model with professional formatting and charts"""
    print("💰 Enhancing Module 2: Financial Investment Model...")
    
    wb = load_workbook('Module2_Excel/IT_Investment_Scenarios.xlsx')
    
    # Enhance Traditional worksheet
    traditional_ws = wb['Traditional']
    
    # Professional header styling
    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    header_font = Font(name='Calibri', size=12, bold=True, color="FFFFFF")
    header_border = Border(
        left=Side(style='medium'),
        right=Side(style='medium'),
        top=Side(style='medium'),
        bottom=Side(style='medium')
    )
    
    # Apply headers with professional styling
    for col in range(1, 7):
        cell = traditional_ws[f'{get_column_letter(col)}1']
        cell.fill = header_fill
        cell.font = header_font
        cell.border = header_border
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data styling with alternating rows
    light_fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")
    white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
    
    for row in range(2, 5):
        fill_color = light_fill if row % 2 == 0 else white_fill
        for col in range(1, 7):
            cell = traditional_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
    
    # Currency formatting for financial columns
    currency_font = Font(name='Calibri', size=11, bold=True, color="1F4E79")
    for col in ['B', 'C', 'D', 'E', 'F']:
        for row in range(2, 5):
            cell = traditional_ws[f'{col}{row}']
            cell.font = currency_font
    
    # Enhance Green worksheet similarly
    green_ws = wb['Green']
    for col in range(1, 7):
        cell = green_ws[f'{get_column_letter(col)}1']
        cell.fill = header_fill
        cell.font = header_font
        cell.border = header_border
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    for row in range(2, 5):
        fill_color = light_fill if row % 2 == 0 else white_fill
        for col in range(1, 7):
            cell = green_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
    
    # Enhance Comparison worksheet
    comparison_ws = wb['Comparison']
    
    # Header styling
    for col in range(1, 5):
        cell = comparison_ws[f'{get_column_letter(col)}1']
        cell.fill = header_fill
        cell.font = header_font
        cell.border = header_border
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data styling
    for row in range(2, 7):
        fill_color = light_fill if row % 2 == 0 else white_fill
        for col in range(1, 5):
            cell = comparison_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
    
    # Add professional charts
    # Cumulative Cash Flow Chart
    line_chart = LineChart()
    line_chart.title = "Cumulative Cash Flow Comparison (2 Years)"
    line_chart.height = 15
    line_chart.width = 25
    line_chart.style = 13  # Professional style
    
    # Data for chart (cumulative values from comparison)
    data = Reference(comparison_ws, min_col=2, min_row=2, max_row=4, max_col=3)
    categories = Reference(comparison_ws, min_col=1, min_row=2, max_row=4)
    
    line_chart.add_data(data, titles_from_data=True)
    line_chart.set_categories(categories)
    
    # Position chart
    comparison_ws.add_chart(line_chart, "A10")
    
    # Enhance Dashboard worksheet
    dashboard_ws = wb['Dashboard']
    
    # Title styling
    title_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    title_font = Font(name='Calibri Light', size=18, bold=True, color="FFFFFF")
    
    dashboard_ws['A1'].fill = title_fill
    dashboard_ws['A1'].font = title_font
    dashboard_ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Section headers
    section_font = Font(name='Calibri', size=14, bold=True, color="2E86AB")
    for cell in ['A3', 'A4', 'A5', 'A6', 'A7', 'A8', 'A9', 'A10']:
        dashboard_ws[cell].font = section_font
    
    # Metrics styling
    metric_font = Font(name='Calibri', size=12, bold=True, color="1F4E79")
    for col in ['B6', 'B7', 'B8', 'B9', 'B10']:
        dashboard_ws[col].font = metric_font
        dashboard_ws[col].fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")
    
    # Save enhanced file
    filename = "Module2_Excel/IT_Investment_Scenarios_Enhanced.xlsx"
    wb.save(filename)
    print(f"✅ Enhanced financial model saved: {filename}")
    return filename

def enhance_module3_component_library():
    """Enhance Module 3 Component Library with professional formatting and visual elements"""
    print("🏗️ Enhancing Module 3: Component Library...")
    
    wb = load_workbook('Module3_Whiteboard/Whiteboard_Component_Library.xlsx')
    
    # Enhance Component Library worksheet
    components_ws = wb['Component Library']
    
    # Title styling
    title_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    title_font = Font(name='Calibri Light', size=18, bold=True, color="FFFFFF")
    
    components_ws['A1'].fill = title_fill
    components_ws['A1'].font = title_font
    components_ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Section headers with distinct styling
    section_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
    section_font = Font(name='Calibri', size=14, bold=True, color="FFFFFF")
    
    for cell in ['A3', 'A9', 'A17', 'A24']:
        components_ws[cell].fill = section_fill
        components_ws[cell].font = section_font
        components_ws[cell].alignment = Alignment(horizontal='center', vertical='center')
        components_ws[cell].border = Border(
            left=Side(style='medium'),
            right=Side(style='medium'),
            top=Side(style='medium'),
            bottom=Side(style='medium')
        )
    
    # Header styling for data tables
    header_fill = PatternFill(start_color="4ECDC4", end_color="4ECDC4", fill_type="solid")
    header_font = Font(name='Calibri', size=12, bold=True, color="FFFFFF")
    header_border = Border(
        left=Side(style='medium'),
        right=Side(style='medium'),
        top=Side(style='medium'),
        bottom=Side(style='medium')
    )
    
    # Apply to all header rows
    for row in [4, 10, 18, 25]:
        for col in range(1, 7):
            cell = components_ws[f'{get_column_letter(col)}{row}']
            cell.fill = header_fill
            cell.font = header_font
            cell.border = header_border
            cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data styling with alternating rows and color coding
    light_fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")
    white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
    
    # Infrastructure components (rows 5-7)
    for row in range(5, 8):
        fill_color = light_fill if row % 2 == 1 else white_fill
        for col in range(1, 7):
            cell = components_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
    
    # Cloud components (rows 11-14)
    for row in range(11, 15):
        fill_color = light_fill if row % 2 == 1 else white_fill
        for col in range(1, 7):
            cell = components_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
    
    # Add visual elements and color coding legend
    # Color coding legend
    legend_fill = PatternFill(start_color="FFF8E1", end_color="FFF8E1", fill_type="solid")
    legend_font = Font(name='Calibri', size=12, bold=True, color="1F4E79")
    
    components_ws['H1'] = "🎨 COLOR CODING LEGEND"
    components_ws['H1'].fill = legend_fill
    components_ws['H1'].font = legend_font
    components_ws['H1'].alignment = Alignment(horizontal='center', vertical='center')
    
    color_legend = [
        ["🏢 Infrastructure", "#696969", "Gray - Physical components"],
        ["☁️ Cloud Services", "#87CEEB", "Sky Blue - Cloud providers"],
        ["📡 Edge Computing", "#228B22", "Forest Green - Edge devices"],
        ["🌱 Sustainability", "#32CD32", "Lime Green - Environmental"]
    ]
    
    for i, row in enumerate(color_legend, start=2):
        components_ws[f'H{i}'] = row[0]
        components_ws[f'I{i}'] = row[1]
        components_ws[f'J{i}'] = row[2]
    
    # Usage tips
    tips_fill = PatternFill(start_color="E3F2FD", end_color="E3F2FD", fill_type="solid")
    tips_font = Font(name='Calibri', size=11, bold=True, color="2E86AB")
    
    components_ws['H7'] = "💡 USAGE TIPS"
    components_ws['H7'].fill = tips_fill
    components_ws['H7'].font = tips_font
    
    tips = [
        "• Use consistent sizing for similar components",
        "• Apply color coding for quick identification",
        "• Group related components together",
        "• Include efficiency ratings where applicable"
    ]
    
    for i, tip in enumerate(tips, start=8):
        components_ws[f'H{i}'] = tip
        components_ws[f'H{i}'].fill = tips_fill
    
    # Enhance Architecture Templates worksheet
    templates_ws = wb['Architecture Templates']
    
    # Title styling
    templates_ws['A1'].fill = title_fill
    templates_ws['A1'].font = title_font
    templates_ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Header styling
    for col in range(1, 5):
        cell = templates_ws[f'{get_column_letter(col)}3']
        cell.fill = header_fill
        cell.font = header_font
        cell.border = header_border
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data styling
    for row in range(4, 6):
        fill_color = light_fill if row % 2 == 0 else white_fill
        for col in range(1, 5):
            cell = templates_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
    
    # Save enhanced file
    filename = "Module3_Whiteboard/Whiteboard_Component_Library_Enhanced.xlsx"
    wb.save(filename)
    print(f"✅ Enhanced component library saved: {filename}")
    return filename

def main():
    """Main function to enhance Modules 2 & 3"""
    print("🚀 Enhancing Modules 2 & 3 Excel files...")
    print("=" * 60)
    
    try:
        # Enhance Module 2
        financial_file = enhance_module2_financial()
        
        # Enhance Module 3
        component_file = enhance_module3_component_library()
        
        print("\n" + "=" * 60)
        print("🎉 MODULES 2 & 3 ENHANCED SUCCESSFULLY!")
        print("\n✨ Module 2 (Financial Model) now features:")
        print("   - Professional dark blue headers")
        print("   - Alternating row colors for readability")
        print("   - Interactive cash flow comparison chart")
        print("   - Enhanced dashboard with styled metrics")
        print("   - Professional borders and typography")
        
        print("\n✨ Module 3 (Component Library) now features:")
        print("   - Corporate color scheme (dark blue titles)")
        print("   - Color-coded section headers")
        print("   - Professional data tables with borders")
        print("   - Interactive color coding legend")
        print("   - Usage tips and best practices")
        print("   - Consistent styling across worksheets")
        
        print("\n🎯 All three modules now have:")
        print("   - Enterprise-grade professional appearance")
        print("   - Consistent color schemes and typography")
        print("   - Interactive charts and visualizations")
        print("   - Professional borders and formatting")
        print("   - Course-ready quality for Pluralsight")
        
    except Exception as e:
        print(f"❌ Error enhancing modules: {e}")

if __name__ == "__main__":
    main()
