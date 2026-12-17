import requests

# Якщо httpbin.org зависатиме — заміни на "httpbingo.org"
HOST = "httpbin.org"

print("=== 1. GET з параметрами (params=) ===")
r_get = requests.get(
    f"https://{HOST}/get",
    params={"name": "Dmytro", "group": "TA-32"},
)
print("Status:", r_get.status_code)
print("Headers:", r_get.headers)
print("Text:\n", r_get.text)

print("\n=== 2. POST зі словником через json= ===")
r_post_json = requests.post(
    f"https://{HOST}/post",
    json={"name": "Dmytro", "group": "TA-32"},
)
print("Status:", r_post_json.status_code)
print("Headers:", r_post_json.headers)
print("Text:\n", r_post_json.text)

print("\n=== 3. POST зі словником через data= ===")
r_post_data = requests.post(
    f"https://{HOST}/post",
    data={"name": "Dmytro", "group": "TA-32"},
)
print("Status:", r_post_data.status_code)
print("Headers:", r_post_data.headers)
print("Text:\n", r_post_data.text)
