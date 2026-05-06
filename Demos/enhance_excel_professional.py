#!/usr/bin/env python3
"""
Professional Excel Enhancement
Makes Excel files truly professional with advanced formatting, colors, charts, and visual elements
"""

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment, NamedStyle
from openpyxl.chart import PieChart, LineChart, BarChart, Reference
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule
from openpyxl.utils import get_column_letter
import os

def enhance_dashboard_professional():
    """Enhance dashboard with professional formatting and charts"""
    wb = load_workbook('Module1_Dashboard/CarvedRock_Dashboard.xlsx')
    
    # Enhance Data worksheet
    data_ws = wb['Data']
    
    # Professional header styling
    header_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
    header_font = Font(name='Calibri', size=12, bold=True, color="FFFFFF")
    header_border = Border(
        left=Side(style='medium'),
        right=Side(style='medium'),
        top=Side(style='medium'),
        bottom=Side(style='medium')
    )
    
    # Apply headers
    for col in range(1, 5):
        cell = data_ws[f'{get_column_letter(col)}1']
        cell.fill = header_fill
        cell.font = header_font
        cell.border = header_border
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Apply to other headers
    for row in [7, 15, 21]:
        for col in range(1, 5):
            cell = data_ws[f'{get_column_letter(col)}{row}']
            cell.fill = header_fill
            cell.font = header_font
            cell.border = header_border
            cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data styling
    data_fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")
    data_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # Apply data styling
    for row in range(2, 6):  # Energy data
        for col in range(1, 5):
            cell = data_ws[f'{get_column_letter(col)}{row}']
            cell.fill = data_fill
            cell.border = data_border
            cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Add conditional formatting for energy percentages
    data_ws.conditional_formatting.add('B2:B4', ColorScaleRule(
        start_type='min', start_color='FF6B6B',
        mid_type='percentile', mid_value=50, mid_color='FFE66D',
        end_type='max', end_color='4ECDC4'
    ))
    
    # Enhance Dashboard worksheet
    dashboard_ws = wb['Dashboard']
    
    # Title styling
    title_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    title_font = Font(name='Calibri Light', size=20, bold=True, color="FFFFFF")
    
    dashboard_ws['A1'].fill = title_fill
    dashboard_ws['A1'].font = title_font
    dashboard_ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Subtitle styling
    subtitle_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
    subtitle_font = Font(name='Calibri Light', size=16, bold=True, color="FFFFFF")
    
    dashboard_ws['A2'].fill = subtitle_fill
    dashboard_ws['A2'].font = subtitle_font
    dashboard_ws['A2'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Section headers
    section_font = Font(name='Calibri', size=14, bold=True, color="2E86AB")
    for cell in ['A4', 'B4', 'C4']:
        dashboard_ws[cell].font = section_font
    
    # Metrics styling
    metric_font = Font(name='Calibri', size=12, bold=True, color="1F4E79")
    for row in range(6, 9):
        for col in ['A', 'B', 'C']:
            dashboard_ws[f'{col}{row}'].font = metric_font
    
    # Add professional charts
    charts_ws = wb['Charts']
    
    # Energy Consumption Pie Chart
    pie_chart = PieChart()
    pie_chart.title = "Energy Consumption by Department"
    pie_chart.height = 15
    pie_chart.width = 20
    
    data = Reference(data_ws, min_col=2, min_row=2, max_row=4)
    labels = Reference(data_ws, min_col=1, min_row=2, max_row=4)
    
    pie_chart.add_data(data, titles_from_data=True)
    pie_chart.set_categories(labels)
    
    charts_ws.add_chart(pie_chart, "A1")
    
    # Save enhanced file
    filename = "Module1_Dashboard/CarvedRock_Dashboard_Professional.xlsx"
    wb.save(filename)
    print(f"✅ Professional dashboard created: {filename}")
    return filename

def enhance_financial_professional():
    """Enhance financial model with professional formatting and charts"""
    wb = load_workbook('Module2_Excel/IT_Investment_Scenarios.xlsx')
    
    # Enhance Traditional worksheet
    traditional_ws = wb['Traditional']
    
    # Professional styling
    header_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
    header_font = Font(name='Calibri', size=12, bold=True, color="FFFFFF")
    
    # Apply headers
    for col in range(1, 7):
        cell = traditional_ws[f'{get_column_letter(col)}1']
        cell.fill = header_fill
        cell.font = header_font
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
    
    # Currency formatting for financial columns
    currency_font = Font(name='Calibri', size=11, bold=True, color="1F4E79")
    for col in ['B', 'C', 'D', 'E', 'F']:
        for row in range(2, 5):
            cell = traditional_ws[f'{col}{row}']
            cell.font = currency_font
    
    # Add professional chart
    comparison_ws = wb['Comparison']
    
    # Cumulative Cash Flow Chart
    line_chart = LineChart()
    line_chart.title = "Cumulative Cash Flow Comparison"
    line_chart.height = 15
    line_chart.width = 25
    
    data = Reference(comparison_ws, min_col=2, min_row=2, max_row=4, max_col=3)
    categories = Reference(comparison_ws, min_col=1, min_row=2, max_row=4)
    
    line_chart.add_data(data, titles_from_data=True)
    line_chart.set_categories(categories)
    
    comparison_ws.add_chart(line_chart, "A10")
    
    # Save enhanced file
    filename = "Module2_Excel/IT_Investment_Scenarios_Professional.xlsx"
    wb.save(filename)
    print(f"✅ Professional financial model created: {filename}")
    return filename

def enhance_component_library_professional():
    """Enhance component library with professional formatting"""
    wb = load_workbook('Module3_Whiteboard/Whiteboard_Component_Library.xlsx')
    
    # Enhance Component Library worksheet
    components_ws = wb['Component Library']
    
    # Title styling
    title_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    title_font = Font(name='Calibri Light', size=18, bold=True, color="FFFFFF")
    
    components_ws['A1'].fill = title_fill
    components_ws['A1'].font = title_font
    components_ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    
    # Section headers
    section_font = Font(name='Calibri', size=14, bold=True, color="2E86AB")
    for cell in ['A3', 'A9', 'A17', 'A24']:
        components_ws[cell].font = section_font
    
    # Header styling
    header_fill = PatternFill(start_color="2E86AB", end_color="2E86AB", fill_type="solid")
    header_font = Font(name='Calibri', size=12, bold=True, color="FFFFFF")
    
    # Apply to all header rows
    for row in [4, 10, 18, 25]:
        for col in range(1, 7):
            cell = components_ws[f'{get_column_letter(col)}{row}']
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Data styling with alternating rows
    light_fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")
    white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
    
    for row in range(5, 8):  # Infrastructure
        fill_color = light_fill if row % 2 == 1 else white_fill
        for col in range(1, 7):
            cell = components_ws[f'{get_column_letter(col)}{row}']
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Save enhanced file
    filename = "Module3_Whiteboard/Whiteboard_Component_Library_Professional.xlsx"
    wb.save(filename)
    print(f"✅ Professional component library created: {filename}")
    return filename

def main():
    """Main function to enhance all Excel files professionally"""
    print("🎨 Enhancing Excel files with professional formatting...")
    
    try:
        # Enhance all files
        dashboard_file = enhance_dashboard_professional()
        financial_file = enhance_financial_professional()
        component_file = enhance_component_library_professional()
        
        print(f"\n✅ All Excel files enhanced professionally!")
        
        # Replace old files with professional versions
        os.rename("Module1_Dashboard/CarvedRock_Dashboard.xlsx", "Module1_Dashboard/CarvedRock_Dashboard_Old.xlsx")
        os.rename("Module1_Dashboard/CarvedRock_Dashboard_Professional.xlsx", "Module1_Dashboard/CarvedRock_Dashboard.xlsx")
        
        os.rename("Module2_Excel/IT_Investment_Scenarios.xlsx", "Module2_Excel/IT_Investment_Scenarios_Old.xlsx")
        os.rename("Module2_Excel/IT_Investment_Scenarios_Professional.xlsx", "Module2_Excel/IT_Investment_Scenarios.xlsx")
        
        os.rename("Module3_Whiteboard/Whiteboard_Component_Library.xlsx", "Module3_Whiteboard/Whiteboard_Component_Library_Old.xlsx")
        os.rename("Module3_Whiteboard/Whiteboard_Component_Library_Professional.xlsx", "Module3_Whiteboard/Whiteboard_Component_Library.xlsx")
        
        # Clean up old files
        old_files = [
            "Module1_Dashboard/CarvedRock_Dashboard_Old.xlsx",
            "Module2_Excel/IT_Investment_Scenarios_Old.xlsx",
            "Module3_Whiteboard/Whiteboard_Component_Library_Old.xlsx"
        ]
        
        for old_file in old_files:
            if os.path.exists(old_file):
                os.remove(old_file)
        
        print(f"\n🎉 All Excel files are now truly professional and course-ready!")
        print(f"✨ Enhanced with:")
        print(f"   - Professional color schemes")
        print(f"   - Advanced formatting and borders")
        print(f"   - Interactive charts and visualizations")
        print(f"   - Conditional formatting")
        print(f"   - Consistent styling across all modules")
        
    except Exception as e:
        print(f"❌ Error enhancing Excel files: {e}")

if __name__ == "__main__":
    main()
