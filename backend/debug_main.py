from fastapi import FastAPI
from src.api.chat_endpoint import router as chat_router
from src.middleware.error_handler import setup_error_handlers
from src.config import settings
import uvicorn


app = FastAPI(title="Todo Management API - DEBUG", version="1.0.0")

# Setup error handlers
setup_error_handlers(app)

# Include the chat router
app.include_router(chat_router)


@app.get("/")
async def root():
    return {"message": "Welcome to the Todo Management API - DEBUG VERSION"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "debug": "This is the correct app"}

@app.get("/debug-routes")
async def debug_routes():
    routes = [{"path": route.path, "methods": route.methods} for route in app.routes]
    return {"routes": routes}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8002,
        reload=True
    )