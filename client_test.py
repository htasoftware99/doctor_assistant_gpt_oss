import requests 

API_URL = "http://127.0.0.1:8000/chat"

name = input("What is your name? ") 
age = int(input("How old are you? "))

print("\n Chat started. Type quit to exit.")

while True:

    user_msg = input(f"{name}: ") 
    if user_msg.lower() == "quit":
        print("The program was terminated.")
        break

    payload = {
        "name": name,
        "age": age,
        "message": user_msg
    }

    try:
        res = requests.post(API_URL, json=payload, timeout=30)

        if res.status_code == 200:
            print(f"Doctor Assistant: {res.json()["response"]}")
        else:
            print("Error", res.status_code, res.text)
    except requests.exceptions.RequestException as e:
        print("Connection Error: ", e)