from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pathlib import Path

from .database import engine, get_db, Base
from . import models
from .pdf_engine import generate_report_pdf

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AW Client Report Portal")

# Directories
BASE_DIR = Path(__file__).resolve().parent.parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request, db: Session = Depends(get_db)):
    clients = db.query(models.Client).all()
    return templates.TemplateResponse(request=request, name="index.html", context={"clients": clients})

@app.post("/clients/add")
async def add_client(
    name: str = Form(...),
    has_spouse: bool = Form(False),
    monthly_inflow: float = Form(0.0),
    monthly_outflow: float = Form(0.0),
    db: Session = Depends(get_db)
):
    new_client = models.Client(
        name=name,
        has_spouse=has_spouse,
        monthly_inflow=monthly_inflow,
        monthly_outflow=monthly_outflow
    )
    db.add(new_client)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/report/client/{client_id}", response_class=HTMLResponse)
async def report_form(request: Request, client_id: int, db: Session = Depends(get_db)):
    client = db.query(models.Client).filter(models.Client.id == client_id).first()
    return templates.TemplateResponse(request=request, name="report_form.html", context={"client": client})

@app.post("/generate_pdfs")
async def generate_pdfs(
    client_id: int = Form(...),
    inflow: float = Form(0.0),
    outflow: float = Form(0.0),
    fica_balance: float = Form(0.0),
    investment_balance: float = Form(0.0),
    c1_retirement: float = Form(0.0),
    c2_retirement: float = Form(0.0),
    joint_checking: float = Form(0.0),
    joint_savings: float = Form(0.0),
    joint_brokerage: float = Form(0.0),
    trust_value: float = Form(0.0),
    liabilities: float = Form(0.0),
    db: Session = Depends(get_db),
):
    client = db.query(models.Client).filter(models.Client.id == client_id).first()
    data = {
        "name": client.name if client else "Unknown Client",
        "inflow": inflow,
        "outflow": outflow,
        "fica_balance": fica_balance,
        "investment_balance": investment_balance,
        "c1_retirement": c1_retirement,
        "c2_retirement": c2_retirement,
        "joint_checking": joint_checking,
        "joint_savings": joint_savings,
        "joint_brokerage": joint_brokerage,
        "trust_value": trust_value,
        "liabilities": liabilities
    }
    
    pdf_buffer = generate_report_pdf(data)
    filename = f"{client.name.replace(' ', '_')}_Quarterly_Report.pdf" if client else "Quarterly_Report.pdf"
    
    return StreamingResponse(
        pdf_buffer, 
        media_type="application/pdf", 
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
