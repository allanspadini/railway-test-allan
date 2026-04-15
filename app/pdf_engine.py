import os
from io import BytesIO
from reportlab.lib.pagesizes import landscape, letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def generate_report_pdf(data: dict) -> BytesIO:
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=landscape(letter))
    width, height = landscape(letter)
    
    # ------------------ PAGE 1: SACS ------------------ #
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width / 2.0, height - 50, "Simple Automated Cashflow System (SACS)")
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2.0, height - 70, f"Client: {data.get('name', 'Client')}")
    
    inflow_x = width * 0.25
    inflow_y = height * 0.55
    r = 90
    
    outflow_x = width * 0.75
    outflow_y = height * 0.55
    
    pr_x = width * 0.50
    pr_y = height * 0.25
    
    # Draw Inflow (Green)
    c.setFillColor(colors.HexColor("#34A853"))
    c.circle(inflow_x, inflow_y, r, fill=1, stroke=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(inflow_x, inflow_y + 20, "INFLOW")
    
    c.rect(inflow_x - 40, inflow_y - 15, 80, 25, fill=1, stroke=0)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(inflow_x, inflow_y - 5, f"${float(data.get('inflow', 0)):,.2f}")
    
    c.setFont("Helvetica", 10)
    c.drawCentredString(inflow_x, inflow_y - 70, "$1,000 Floor")
    c.line(inflow_x - 60, inflow_y - 60, inflow_x + 60, inflow_y - 60)
    
    # Draw Outflow (Red)
    c.setFillColor(colors.HexColor("#EA4335"))
    c.circle(outflow_x, outflow_y, r, fill=1, stroke=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(outflow_x, outflow_y + 20, "OUTFLOW")
    
    c.rect(outflow_x - 40, outflow_y - 15, 80, 25, fill=1, stroke=0)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(outflow_x, outflow_y - 5, f"${float(data.get('outflow', 0)):,.2f}")
    
    c.setFont("Helvetica", 10)
    c.drawCentredString(outflow_x, outflow_y - 70, "$1,000 Floor")
    c.line(outflow_x - 60, outflow_y - 60, outflow_x + 60, outflow_y - 60)
    
    # Draw Private Reserve (Blue)
    c.setFillColor(colors.HexColor("#4285F4"))
    c.circle(pr_x, pr_y, r, fill=1, stroke=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(pr_x, pr_y + 10, "PRIVATE")
    c.drawCentredString(pr_x, pr_y - 10, "RESERVE")
    
    # Arrow drawing
    c.setStrokeColor(colors.black)
    c.setLineWidth(2)
    c.line(inflow_x + r, inflow_y, outflow_x - r, outflow_y)
    c.line(inflow_x, inflow_y - r, pr_x - r * 0.7, pr_y + r * 0.7)
    
    # Excess calc
    excess = float(data.get('inflow', 0)) - float(data.get('outflow', 0))
    c.setFillColor(colors.white)
    c.rect(width * 0.5 - 50, inflow_y - 12, 100, 25, fill=1, stroke=1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica", 10)
    c.drawCentredString(width * 0.5, inflow_y - 5, f"X = ${excess:,.2f}/mo*")
    
    c.showPage()
    
    # ------------------ PAGE 2: TCC ------------------ #
    c.setStrokeColor(colors.lightgrey)
    c.setLineWidth(1)
    c.line(width / 2.0, height, width / 2.0, 0)
    c.line(0, height / 2.0, width, height / 2.0)
    
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(30, height - 30, f"NAME: {data.get('name', 'Sample Client')}")
    
    gt_val = float(data.get('c1_retirement', 0)) + float(data.get('c2_retirement', 0)) + float(data.get('joint_checking', 0)) + float(data.get('joint_savings', 0)) + float(data.get('joint_brokerage', 0)) + float(data.get('trust_value', 0))
    
    # Grand Total
    c.setFillColor(colors.HexColor("#404040"))
    c.rect(width / 2.0 - 75, height - 60, 150, 40, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(width / 2.0, height - 35, "GRAND TOTAL")
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width / 2.0, height - 50, f"${gt_val:,.2f}")
    
    # Client 1 Block
    c.setFillColor(colors.HexColor("#607D3B"))
    c.ellipse(width * 0.25 - 40, height - 70, width * 0.25 + 40, height - 120, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(width * 0.25, height - 90, "Client 1")
    
    c.setFillColor(colors.HexColor("#404040"))
    c.rect(50, height - 110, 120, 40, fill=1)
    c.setFillColor(colors.white)
    c.drawCentredString(110, height - 85, "Client 1 Retirement Only")
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(110, height - 100, f"${float(data.get('c1_retirement', 0)):,.2f}")
    
    # Client 2 Block
    c.setFillColor(colors.HexColor("#607D3B"))
    c.ellipse(width * 0.75 - 40, height - 70, width * 0.75 + 40, height - 120, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(width * 0.75, height - 90, "Client 2")
    
    c.setFillColor(colors.HexColor("#404040"))
    c.rect(width - 170, height - 110, 120, 40, fill=1)
    c.setFillColor(colors.white)
    c.drawCentredString(width - 110, height - 85, "Client 2 Retirement Only")
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width - 110, height - 100, f"${float(data.get('c2_retirement', 0)):,.2f}")
    
    def draw_bubble(cx, cy, label, value):
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.black)
        c.setLineWidth(1)
        c.circle(cx, cy, 45, fill=1, stroke=1)
        c.setFillColor(colors.black)
        c.setFont("Helvetica", 8)
        c.drawCentredString(cx, cy + 10, label)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(cx, cy - 5, f"${value:,.2f}")
    
    draw_bubble(width * 0.25, height * 0.65, "Roth / 401K", float(data.get('c1_retirement', 0)))
    draw_bubble(width * 0.75, height * 0.65, "Roth / 401K", float(data.get('c2_retirement', 0)))
    draw_bubble(width * 0.20, height * 0.30, "Main Checking", float(data.get('joint_checking', 0)))
    draw_bubble(width * 0.35, height * 0.20, "Savings", float(data.get('joint_savings', 0)))
    
    c.circle(width / 2.0, height * 0.35, 60, fill=1, stroke=1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica", 10)
    c.drawCentredString(width / 2.0, height * 0.35 + 15, "Family Trust")
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width / 2.0, height * 0.35 - 5, f"${float(data.get('trust_value', 0)):,.2f}")
    
    c.setFillColor(colors.lightgrey)
    c.rect(width / 2.0 - 60, 40, 120, 60, fill=1, stroke=1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(width / 2.0, 85, "Liabilities:")
    c.setFont("Helvetica", 10)
    c.drawCentredString(width / 2.0, 65, f"Loans: ${float(data.get('liabilities', 0)):,.2f}")
    
    c.save()
    buffer.seek(0)
    return buffer
