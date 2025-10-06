# middleware.py
import time
from fastapi import Request, Response

# Custom request logging middleware
async def log_requests(request: Request, call_next):
    start_time = time.time()
    
    # Process request
    response: Response = await call_next(request)
    
    # Calculate process time
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(round(process_time, 4))
    
    # Log request details
    print(f"[LOG] {request.method} {request.url} - {response.status_code} - {process_time:.4f}s")
    
    return response
