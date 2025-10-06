from fastapi import FastAPI
from database import engine, Base
from authRoute import router as AuthRouter
from admin import router as AdminRouter
from middleware import log_requests
from fastapi.middleware.cors import CORSMiddleware   
#from protected import router as ProtectedRouter

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.middleware("http")(log_requests)

# ✅ CORS setup
origins = [
    "http://localhost:8000",   # React frontend
    "http://jwtP99.com",   # Local frontend
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # ["*"] to allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(AdminRouter)
app.include_router(AuthRouter)

#app.include_router(ProtectedRouter)

@app.get("/")
def read_root():
    return {"JWT": "Authentication"}