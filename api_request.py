import json
import ssl
import urllib.request
import urllib.error

def fetch_json(url):
    context = ssl.create_default_context()

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Python-Client/1.0",
            "Accept": "application/json"
        },
        method="GET"
    )

    try:
        with urllib.request.urlopen(
            request,
            context=context,
            timeout=10
        ) as response:
            
            status = response.status
            content = response.read().decode("utf-8")
            
            if status == 200:
                data = json.loads(content)
                return data

            raise Exception(f"HTTP Error: {status}")
        
    except urllib.error.HTTPError as error:
        print(f"HTTP Error: {error.code}")
    except urllib.error.URLError as error:
        print(f"Connection Error: {error.reason}")
    except json.JSONDecodeError:
        print("Invalid JSON response")
    except TimeoutError:
        print("Request timed out")
        
    return None

result = fetch_json("https://jsonplaceholder.typicode.com/users")
if result:
    print(json.dumps(result, indent=4))