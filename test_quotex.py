import subprocess
import sys

print("=" * 50)
print("QUOTEX API TEST - RAILWAY")
print("=" * 50)

# Install the API
print("Installing QuotexAPI...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "git+https://github.com/ChipaDevTeam/QuotexAPI.git"])

from QuotexAPI import QuotexAPI

print("Connecting to Quotex...")
client = QuotexAPI(
    email="wasihar465@4nly.com",
    password="VIKRANTH2009"
)

client.connect()
print("✅ Connected!")

client.change_balance("PRACTICE")
print("✅ Demo mode!")

print("Getting USDBRL-OTC candles...")
candles = client.get_candles(asset="USDBRL-OTC", period=60)
print(f"✅ Got {len(candles)} candles!")

if candles:
    last = candles[-1]
    print(f"Last: Open={last.get('open')} Close={last.get('close')}")
