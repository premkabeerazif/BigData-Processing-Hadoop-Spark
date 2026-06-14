import pandas as pd
import matplotlib.pyplot as plt

# Read Spark output
data = pd.read_csv(
    '/home/hadoop/spark_results/part-00000-b235735e-a9b5-40b7-97db-03eac1951c0d-c000.csv',
    header=None,
    names=['Rating', 'Count']
)

# Create bar chart
plt.figure(figsize=(8,5))
plt.bar(data['Rating'].astype(str), data['Count'])

# Labels
plt.xlabel('Customer Rating')
plt.ylabel('Number of Reviews')
plt.title('Amazon Electronics Customer Rating Distribution')

# Save graph
plt.savefig('rating_distribution.png')

print("Visualization created successfully.")
