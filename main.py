from fastapi import FastAPI

# Initialize the FastAPI application
app = FastAPI()

# Define the route for the root URL ("/") for a GET request
@app.get("/")
def read_root():
    return {"Hello": "World"}

# Define another route with a path parameter
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

# new endpoint
@app.get("/new")
def new_endpoint():
    return {"message": "this is a new endpoint"}
