import os

folder = "outputs/accounts"

accounts = os.listdir(folder)

v1 = 0
v2 = 0

for acc in accounts:

    if os.path.exists(f"{folder}/{acc}/v1"):
        v1 += 1

    if os.path.exists(f"{folder}/{acc}/v2"):
        v2 += 1

print("Accounts processed:",len(accounts))
print("Agents generated v1:",v1)
print("Agents updated v2:",v2)