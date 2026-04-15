from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Client(Base):
    __tablename__ = "clients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    dob = Column(String, nullable=True) # YYYY-MM-DD
    age = Column(Integer, nullable=True)
    ssn_last_four = Column(String, nullable=True)
    
    # Spouse Info
    has_spouse = Column(Boolean, default=False)
    spouse_name = Column(String, nullable=True)
    spouse_dob = Column(String, nullable=True)
    spouse_age = Column(Integer, nullable=True)
    spouse_ssn_last_four = Column(String, nullable=True)
    
    # Financial Static Data
    monthly_inflow = Column(Float, default=0.0)
    monthly_outflow = Column(Float, default=0.0)
    private_reserve_target = Column(Float, default=0.0)
    
    accounts = relationship("Account", back_populates="client")

class Account(Base):
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    name = Column(String, nullable=False) # e.g., "Schwab Brokerage"
    type = Column(String, nullable=False) # "retirement", "non_retirement", "trust", "liability"
    owner = Column(String, default="client1") # "client1", "client2", "joint"
    interest_rate = Column(Float, nullable=True) # e.g. 5.5 for a mortgage
    account_number_last_four = Column(String, nullable=True)
    
    client = relationship("Client", back_populates="accounts")
