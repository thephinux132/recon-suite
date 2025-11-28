from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

# Import API routers
from app.api.osint import dorking, subdomain, whois, shodan
from app.api import generative
# from app.core.config import settings

# Create the FastAPI app instance
app = FastAPI(
    title="Recon Suite Backend",
    version="0.1.0",
    # In a production environment, you would want to disable docs unless needed
    # docs_url=None, 
    # redoc_url=None,
)

# -- Middleware Configuration --

# Security Headers Middleware
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    """
    Adds common security headers to all responses. This is a basic but
    important security measure.
    """
    response = await call_next(request)
    response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'; style-src 'self'; object-src 'none'; frame-ancestors 'none';"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response

# CORS (Cross-Origin Resource Sharing) Middleware
# This is necessary to allow the frontend (running on a different port)
# to communicate with the backend.
# IMPORTANT: For production, tighten the origins to only your frontend's domain.
origins = [
    "http://localhost",
    "http://localhost:5173", # Default Vite dev server port
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Or be more restrictive: ["GET", "POST"]
    allow_headers=["*"],
)


# -- API Endpoints --

@app.get("/", tags=["Default"])
def read_root():
    """
    Default root endpoint.
    """
    return {"message": "Welcome to the Recon Suite API"}

@app.get("/health", tags=["Monitoring"])
def check_health():
    """
    A simple health check endpoint to confirm the API is running.
    """
    return {"status": "ok"}

# -- Include API Routers --
# Include the dorking router with a URL prefix and tags for documentation
app.include_router(dorking.router, prefix="/api/v1/osint/dorking", tags=["OSINT - Dorking"])
app.include_router(subdomain.router, prefix="/api/v1/osint/subdomains", tags=["OSINT - Subdomains"])
app.include_router(whois.router, prefix="/api/v1/osint/whois", tags=["OSINT - WHOIS"])
app.include_router(shodan.router, prefix="/api/v1/osint/shodan", tags=["OSINT - Shodan"])

app.include_router(generative.router, prefix="/api/v1", tags=["Generative AI"])
