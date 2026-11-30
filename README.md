Performance analysis of Wi-Fi and 4G LTE networks using real-world measurements, Python and data visualization.
# Wireless Network Performance Analysis

## Project Overview

This academic project focuses on the investigation
and comparative analysis of wireless network
performance using real-world measurements.

## Technologies and Tools

- Wi-Fi 4 (802.11n)
- Wi-Fi 5 (802.11ac)
- 4G LTE / LTE-Advanced
- NetMonster
- WiFiman
- WiFi Analyzer
- Android Engineering Mode

## Research Objectives

- Analyze wireless signal strength and quality.
- Investigate Wi-Fi channel overlap.
- Measure download and upload speeds.
- Compare network latency and jitter.
- Evaluate wireless network performance.

## Measurement Results

| Parameter | 4G LTE | Wi-Fi 5 GHz |
|---|---:|---:|
| Download (Mbps) | 0.7 | 28.8 |
| Upload (Mbps) | 4.1 | 61.4 |
| Latency (ms) | 37 | 158 |
| Jitter (ms) | 10 | 134 |

## Limitations

Wi-Fi 2.4 GHz was investigated through channel
scanning. Separate throughput measurements were
not available.

Different test servers were used, limiting
direct performance comparisons.

## Skills Demonstrated

- Computer Networking
- Wireless Network Diagnostics
- Performance Testing
- Radio Signal Analysis
- Technical Documentation

## Project Status

## Project Status

Data collection, Python analysis, visualization
and GitHub Actions automation completed.

Further measurements are planned.

## Performance Visualization

The following charts were generated automatically
using Python, Pandas, Matplotlib and GitHub Actions.

### Download and Upload Speed

![Network Speed](charts/network_speed.png)

### Network Latency

![Network Latency](charts/latency.png)

### Network Jitter

![Network Jitter](charts/jitter.png)

## Automation

GitHub Actions is used to process the measurement
dataset and automatically generate performance charts.
