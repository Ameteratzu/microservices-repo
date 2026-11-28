from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI()

@app.get("/users")
def get_users():
    return {"users": ["Alice", "Bob", "Charlie"]}