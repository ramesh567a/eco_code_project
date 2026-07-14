from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Local database disk file location
DATABASE_URL = "sqlite:///./ecocode_telemetry.db"

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class AnalysisRecord(Base):
    __tablename__ = "analysis_history"

    id = Column(Integer, primary_key=True, index=True)
    # CHANGED: Uses Python's internal datetime mechanism to store clean timestamp records
    timestamp = Column(DateTime, default=datetime.now)
    execution_time = Column(Float)
    cpu_usage = Column(Float)
    ram_usage = Column(Float)
    carbon_emissions_g = Column(Float)
    status_grade = Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()