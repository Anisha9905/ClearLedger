from fastapi import FastAPI
app = FastAPI(
    title = "ClearLedger API",
    description = "Finance Data and Document Operations Platform",
    version = "1.0.o"
)

@app.get("/health/live")
def health_check():
    return{
        "status": "alive",
        "application":"ClearLedger"
    }