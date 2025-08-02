from fastapi import FastAPI, HTTPException, Query
import requests
import json

app = FastAPI()

@app.get("/send")
def send_otp_via_url(
    phoneno: str = Query(..., description="Phone number to send OTP to"),
    hash_id: str = Query(..., description="Hash ID to include in request")
):
    url = "https://auth.zee5.com/v1/user/sendotp"

    payload = {
        "phoneno": phoneno,
        "platform_name": "hipi",
        "hash_id": hash_id
    }

    headers = {
        'User-Agent': "Mozilla/5.0 (Linux; Android 10; A) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.6834.163 Mobile Safari/537.36",
        'Accept': "application/json",
        'Accept-Encoding': "gzip, deflate, br, zstd",
        'Content-Type': "application/json",
        'sec-ch-ua-platform': "\"Android\"",
        'sec-ch-ua': "\"Not A(Brand\";v=\"8\", \"Chromium\";v=\"132\", \"Android WebView\";v=\"132\"",
        'sec-ch-ua-mobile': "?1",
        'esk': "aGlwaS1kNDE5YTFlNy1hMGJlLTRjZmUtYTg1Ni1lYTZjODBjZmNmNWRfX2dCUWFaTGlOZEdOOVVzQ0taYWxvZ2h6OXQ5U3RXTFNEX18xNzM5NTU0NzcxNDg5",
        'device_id': "hipi-d419a1e7-a0be-4cfe-a856-ea6c80cfcf5d",
        'platform': "hipi",
        'origin': "https://www.hipi.co.in",
        'x-requested-with': "idm.internet.download.manager",
        'sec-fetch-site': "cross-site",
        'sec-fetch-mode': "cors",
        'sec-fetch-dest': "empty",
        'referer': "https://www.hipi.co.in/",
        'accept-language': "en,en-GB;q=0.9,en-US;q=0.8",
        'priority': "u=1, i"
    }

    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        return {
            "status": "Request Sent",
            "zee5_response": response.json()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
