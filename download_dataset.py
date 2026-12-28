from pathlib import Path
from urllib.request import urlretrieve

# Public GitHub mirror of Student Performance Factors (6,607 records, 20 columns).
# Confirm dataset approval and license with your instructor before final submission.
URL = "https://raw.githubusercontent.com/grugg1233/StudentPerformanceFactors/main/StudentPerformanceFactors.csv"
destination = Path("data/StudentPerformanceFactors.csv")
destination.parent.mkdir(parents=True, exist_ok=True)

print("Downloading dataset...")
urlretrieve(URL, destination)
print(f"Saved dataset to: {destination}")
print("Next: open the CSV and check that it contains at least 1,000 rows and 10 columns.")
