import os
import json
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

app = FastAPI()

templates = Jinja2Templates(directory="ui/templates")

OUTPUT_FOLDER = "outputs/accounts"


@app.get("/")
def dashboard(request: Request):

    accounts = os.listdir(OUTPUT_FOLDER)

    total_accounts = len(accounts)

    v1_count = 0
    v2_count = 0

    for acc in accounts:

        if os.path.exists(f"{OUTPUT_FOLDER}/{acc}/v1"):
            v1_count += 1

        if os.path.exists(f"{OUTPUT_FOLDER}/{acc}/v2"):
            v2_count += 1

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "accounts": accounts,
            "total_accounts": total_accounts,
            "v1_count": v1_count,
            "v2_count": v2_count
        }
    )


@app.get("/account/{account_id}")
def account_view(request: Request, account_id: str):

    v1_path = f"{OUTPUT_FOLDER}/{account_id}/v1/memo.json"
    v2_path = f"{OUTPUT_FOLDER}/{account_id}/v2/memo.json"

    v1 = {}
    v2 = {}

    if os.path.exists(v1_path):
        v1 = json.load(open(v1_path))

    if os.path.exists(v2_path):
        v2 = json.load(open(v2_path))

    changes = []

    for key in v2:

        if v1.get(key) != v2.get(key):

            changes.append({
                "field": key,
                "v1": v1.get(key),
                "v2": v2.get(key)
            })

    return templates.TemplateResponse(
        "account.html",
        {
            "request": request,
            "account": account_id,
            "changes": changes
        }
    )