from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}