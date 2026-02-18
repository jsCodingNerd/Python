import matplotlib.pyplot as plt
import pandas as pd

# Sample quarterly data (replace with real-time data sources if needed)
data = {
    'Quarter': ['Q1-2023', 'Q2-2023', 'Q3-2023', 'Q4-2023', 'Q1-2024'],
    'China_Exports_to_US': [380, 390, 400, 415, 425],  # in billions USD
    'US_Exports_to_China': [110, 115, 120, 130, 135],  # in billions USD
    'China_FDI': [300, 250, 200, 150, 115],  # in billions USD
    'Youth_Unemployment': [13.5, 14.0, 14.5, 14.2, 14.2],  # in %
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Plot Trade Data
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(df['Quarter'], df['China_Exports_to_US'], label='China Exports to US')
plt.plot(df['Quarter'], df['US_Exports_to_China'], label='US Exports to China')
plt.title('Bilateral Trade (in Billions USD)')
plt.xlabel('Quarter')
plt.ylabel('Trade Value')
plt.legend()
plt.grid(True)

# Plot FDI and Youth Unemployment
plt.subplot(1, 2, 2)
plt.plot(df['Quarter'], df['China_FDI'], label='FDI Inflows (B USD)', color='green')
plt.plot(df['Quarter'], df['Youth_Unemployment'], label='Youth Unemployment (%)', color='red')
plt.title('FDI & Youth Unemployment Trends')
plt.xlabel('Quarter')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()