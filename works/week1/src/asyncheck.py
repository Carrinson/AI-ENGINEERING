import httpx 
import requests
import asyncio
import time
import json



responses = requests.get('https://httpbin.org/delay/1')

async def httppxx():
    async with httpx.AsyncClient() as client:
        response = await client.get('https://httpbin.org/delay/1')
        print(f"Status Code {response.status_code}")
        print(f" httpx1 {response.json()}")


async def main():
    async with httpx.AsyncClient() as client:
        response = await client.get('https://httpbin.org/delay/1')
    if response.status_code == 200:
        await asyncio.gather(*(httppxx() for i in range(50)))
    else:
        print(f"error {response.status_code}")

if __name__ == "__main__":
    start = time.perf_counter()
    asyncio.run(main())
    elapsed = time.perf_counter() - start
    print(f"httpxget executed in {elapsed:0.2f} seconds.")


def response():
    responseshttp = requests.get('https://httpbin.org/delay/1')    
    print(f"requestss1 {responseshttp.text}")   

def main2():
    responseshttp = requests.get('https://httpbin.org/delay/1')    
    if responseshttp.status_code == 200:
        for i in range(50):
            print(response())
    else:
        print("Errorr")



if __name__ == "__main__":
    start = time.perf_counter()
    main2()
    elapsed = time.perf_counter() - start
    print(f"requestget executed in {elapsed:0.2f} seconds.")


