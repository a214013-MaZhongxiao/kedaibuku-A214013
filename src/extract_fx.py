import json
import os
from datetime import date

import requests

URL = "https://api.bnm.gov.my/public/exchange-rate/GBP?session=0900&quote=rm"
HEADERS = {"Accept": "application/vnd.BNM.API.v1+json"}


def extract_fx():
    os.makedirs("data/lake/bronze", exist_ok=True)
    path = f"data/lake/bronze/fx_gbp_{date.today():%Y%m%d}.json"

    try:
        response = requests.get(URL, headers=HEADERS, timeout=20)
        response.raise_for_status()
        payload = response.json()

    except requests.exceptions.RequestException as e:
        if not os.path.isfile(path):
            raise

        with open(path, "r") as f:
            payload = json.load(f)

        print(f"WARNING: API unavailable: {e}")
        print(f"FALLBACK: Using existing FX file: {path}")
        return path, payload

    with open(path, "w") as f:
        json.dump(payload, f, indent=2)

    return path, payload


if __name__ == "__main__":
    path, payload = extract_fx()
    print("Saved", path)
    print(json.dumps(payload["data"], indent=2))

# cache test
# cache test
