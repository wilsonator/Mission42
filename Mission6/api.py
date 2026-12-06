from fastapi import FastAPI
import time
import requests

ghostwriterIP = "<Insert IP>"

tags_metadata = [
    {
        "name": "Ghostwriter",
        "description": "These APIs are used to interact with Ghostwriter"
    },
    {
        "name":"Weather",
        "description":"APIs for retrieving the weather based on Longitude and Latitude"
    }
]

app = FastAPI(openapi_tags=tags_metadata)



@app.get("/healthcheck")
def healthcheck():
    return("up")

@app.get("/counter")
def counter():
    for i in range(0,10):
        print(i)
        time.sleep(1)
    return("Counting complete")



@app.get("/ghostwriter/healthcheck", tags=["Ghostwriter"])
def ghostwriter_healthcheck():
    response = requests.get("https://" + ghostwriterIP +"/", verify=False)
    if response.status_code == 200:
        return("Ghostwriter is healthy")
    else:
        return("Ghostwriter is not healthy")

@app.get("/ghostwriter/clients", tags=["Ghostwriter"])
def ghostwriter_get_clients():
    response = requests.get("https://" + ghostwriterIP +"/", verify=False)
    return("This enndpoint is under development")

@app.get("/weather", tags=["Weather"])
def get_weather(lat: float, long: float):
    response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=" + str(lat)  + "&longitude=" + str(long) + "&hourly=temperature_2m&current=temperature_2m&temperature_unit=fahrenheit")
    return(response.content)