import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directories
root = Path(__file__).resolve().parents[2]
charts = root / "charts"
charts.mkdir(exist_ok=True)

# Load measurement data
df = pd.read_csv(root / "data/measurements.csv")

# Display measurement results
print("Wireless Network Performance Analysis")
print(df.to_string(index=False))

# Download and upload comparison
df.plot(
    x="network",
    y=["download_mbps", "upload_mbps"],
    kind="bar",
    color=["#3498db", "#2ecc71"]
)

plt.title("Network Speed Comparison")
plt.ylabel("Speed (Mbps)")
plt.xlabel("Network")
plt.xticks(rotation=0)
plt.legend(["Download", "Upload"])
plt.tight_layout()
plt.savefig(charts / "network_speed.png")
plt.close()

# Latency comparison
plt.bar(
    df["network"],
    df["latency_ms"],
    color="#e67e22"
)

plt.title("Network Latency Comparison")
plt.ylabel("Latency (ms)")
plt.tight_layout()
plt.savefig(charts / "latency.png")
plt.close()

# Jitter comparison
plt.bar(
    df["network"],
    df["jitter_ms"],
    color="#9b59b6"
)

plt.title("Network Jitter Comparison")
plt.ylabel("Jitter (ms)")
plt.tight_layout()
plt.savefig(charts / "jitter.png")
plt.close()

print("Charts successfully generated!")
