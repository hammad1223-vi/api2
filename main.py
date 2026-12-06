

from playwright.sync_api import sync_playwright
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://hammadsmsbomber-khaki.vercel.app"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Accept"]
)


class PhoneRequest(BaseModel):
    phone: str


url = "https://portallapp.com"


@app.post("/request")
def submit_request(data: PhoneRequest):
    phone = data.phone

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            try:
                page.goto(
                    url,
                    wait_until="domcontentloaded"
                )

                page.locator("input").first.fill(phone)

                print("Input filled successfully.")

                # No automated OTP submission here.
                print("Phone number entered.")

                page.get_by_role(
                "button",
                name="Get OTP"
                ).click()

                return {
                    "status": "success",
                    "message": phone,
                }

            finally:
                browser.close()

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# Run:
# uvicorn main:app --host 127.0.0.1 --port 8000

