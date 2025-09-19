from sqlalchemy import Column, Integer, String, Text
from backend.database import Base   # ✅ fixed import

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    company = Column(String)
    location = Column(String)
    description = Column(Text)

class Candidate(Base):
    __tablename__ = "candidates"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    resume_text = Column(Text)

class Match(Base):
    __tablename__ = "matches"
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer)
    job_id = Column(Integer)
    score = Column(Integer)
    explanation = Column(Text)
