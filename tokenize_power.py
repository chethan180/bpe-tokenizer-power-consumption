import pandas as pd

# 1. Read CSV (semicolon-separated), low_memory=False avoids dtype warning
df = pd.read_csv("household_power_consumption.txt", sep=";", low_memory=False)

# 2. Replace '?' with 0
df.replace('?', 0, inplace=True)

# 3. Convert numeric columns to float and fix 3 decimals
numeric_cols = df.columns[2:]  # all except Date and Time
for col in numeric_cols:
    df[col] = df[col].astype(float).map(lambda x: f"{x:.3f}")

# 4. Convert each row to BPE-friendly string
def row_to_bpe_string(row):
    return (
        f"DATE={row['Date']}|TIME={row['Time']}|"
        f"GAP={row['Global_active_power']}|GRP={row['Global_reactive_power']}|"
        f"V={row['Voltage']}|GI={row['Global_intensity']}|"
        f"SM1={row['Sub_metering_1']}|SM2={row['Sub_metering_2']}|SM3={row['Sub_metering_3']}"
    )

bpe_lines = df.apply(row_to_bpe_string, axis=1)

# 5. Write to file
with open("household_power_corpus.txt", "w") as f:
    for line in bpe_lines:
        f.write(line + "\n")

print(f"Saved {len(bpe_lines)} lines to 'household_power_corpus.txt'")
