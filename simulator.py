import random

DEVICE_TYPES = ["SmartMeter", "PMU", "DER", "Sensor"]
PROTOCOLS = ["Zigbee", "Wi-SUN", "LoRaWAN"]

SCENARIOS = [
    "High Load","Low Load","Peak Evening Demand","DER Overproduction",
    "Network Congestion","RF Interference","Voltage Fluctuation",
    "Outage Recovery","Firmware Update Handling","Low Battery Sensor Mode",
    "High Latency Cloud Link","Normal Operation"
]

def generate_devices(n=100, seed=None):
    if seed is not None:
        random.seed(seed)
    devices = []
    for i in range(n):
        devices.append({
            "id": i + 1,
            "type": random.choice(DEVICE_TYPES),
            "protocol": random.choice(PROTOCOLS),
            "cpu": random.randint(50, 200),
            "fault_prob": round(random.uniform(0.05, 0.3), 2)
        })
    return devices

def pick_scenarios(k=2):
    return random.sample(SCENARIOS, k)
