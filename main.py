from fastapi import FastAPI
from fastapi.responses import JSONResponse
import requests
from datetime import datetime, timezone 



app = FastAPI()

@app.get("/me") # decorator
def get_profile():
    try: #for error handling
        response = requests.get("https://catfact.ninja/fact", timeout=5)
        if response.status_code == 200:
            fact = response.json().get("fact", "No fact found")
        else:
            fact = "Opps! Unable to fetch cat facts at the moment!"
            
    except Exception:
        fact = "Cat fact service is not available!"

    data = {
        "status": "success",
        "user": {
            "email": "dettah7@gmail.com",
            "name": "Daniel Ettah",
            "stack": "Python/Django",
        },
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "fact": fact
    }

    return JSONResponse(content=data)

if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)


