import pandas as pd
import numpy as np

np.random.seed(42)

n = 3000

data = {
    "cgpa": np.round(np.random.uniform(4.0, 10.0, n), 2),
    "iq": np.random.randint(80, 150, n),
    "skills": np.random.randint(1, 10, n),
}

df = pd.DataFrame(data)

# RULE for target (PLACEMENT LOGIC)
def placement(row):
    if row["cgpa"] > 7.5 and row["iq"] > 110 and row["skills"] > 6:
        return 1
    elif row["cgpa"] > 6.5 and row["iq"] > 100:
        return 1
    else:
        return 0

df["placed"] = df.apply(placement, axis=1)

df.to_csv("students_placement.csv", index=False)

print("Dataset generated successfully with 3000 records!")