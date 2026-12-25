import re

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
RULES = [
    (r"union\s+select|or\s+1=1", "SQL Injection", "T1190"),
    (r"failed password|eventid=4625", "Brute Force", "T1110"),
    (r"eventid=1102", "Log Clearing", "T1070.001"),
]


class Log(BaseModel):
    line: str = Field(min_length=1, max_length=10000)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/classify")
def classify(log: Log):
    return [{"attack": n, "mitre": t} for p, n, t in RULES if re.search(p, log.line, re.IGNORECASE)]
