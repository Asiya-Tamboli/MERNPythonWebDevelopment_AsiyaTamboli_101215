# Import
from fastapi import FastAPI

# Create App
app = FastAPI()

# Call API
@app.get("/a")
def get_message():
    return{"message":"hii asiya here!!!"}