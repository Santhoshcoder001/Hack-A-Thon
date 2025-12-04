from fastapi import FastAPI, HTTPException
from typing import Optional
from pydantic import BaseModel
from app.firewall.manager import FirewallManager
from app.llm.service import MedicalLLMService
from app.utils.logger import AuditLogger
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Medical Query Firewall")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
firewall = FirewallManager()
llm = MedicalLLMService()
logger = AuditLogger()

# Models
class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    allowed: bool
    response: Optional[str] = None
    block_reason: Optional[str] = None
    block_type: Optional[str] = None
    risk_score: float = 0.0
    query: Optional[str] = None
    pii_warning: Optional[str] = None

@app.post("/api/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    # 1. Firewall Check
    check_result = firewall.check_query(request.query)
    
    response_data = {
        "allowed": check_result["allowed"],
        "block_reason": check_result.get("reason"),
        "block_type": check_result.get("block_type"),
        "risk_score": check_result.get("score", 0.0),
        "query": check_result.get("query"),
        "pii_warning": check_result.get("pii_warning")
    }

    if not check_result["allowed"]:
        logger.log_query(request.query, response_data)
        return QueryResponse(
            allowed=False,
            response=None,
            block_reason=check_result["reason"],
            block_type=check_result["block_type"],
            risk_score=check_result.get("score", 0.0),
            query=check_result.get("query"),
            pii_warning=check_result.get("pii_warning")
        )

    # 2. LLM Generation (if allowed)
    llm_response = llm.generate_response(check_result.get("query", request.query))
    
    # Log successful query
    logger.log_query(request.query, {**response_data, "response": llm_response})
    
    return QueryResponse(
        allowed=True,
        response=llm_response,
        risk_score=check_result.get("score", 0.0),
        query=check_result.get("query"),
        pii_warning=check_result.get("pii_warning")
    )

@app.get("/api/logs")
async def get_logs():
    return logger.get_logs()

# Serve static files (Frontend)
app.mount("/", StaticFiles(directory="static", html=True), name="static")
