from fastapi import FastAPI
from app.routes.todos import router as todos_router
from app.middleware.timer import timing_middleware
#implementing cors middleware
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI() 

app.middleware("http")(timing_middleware)
app.add_middleware( CORSMiddleware,
    allow_origins=["*"], # Specific origins
    allow_credentials=True,                   # Allow cookies/auth
    allow_methods=["*"],            # Restricted methods
    allow_headers=["*"],           # Specific headers
    max_age=3600,    )

app.include_router(todos_router)
