import asyncio
from fastapi import FastAPI, Request
import uvicorn
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Import from aiservices instead of defining agents here
from aiservices import run_translation_agents

# Create the FastAPI app
app = FastAPI()

# Mount static files directory
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def index():
    return FileResponse("static/index.html")

@app.post("/translate")
async def translate(request: Request):
    # Expecting a JSON payload with a "message" field
    data = await request.json()
    user_message = data.get("message", "")
    if not user_message:
        return {"error": "No message provided"}

    # Call the function from aiservices
    result = await run_translation_agents(user_message)
    
    return result

if __name__ == "__main__":
    # Run the server with Uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
