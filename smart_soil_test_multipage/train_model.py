import os, pandas as pd, numpy as np, joblib
from sklearn.ensemble import RandomForestRegressor
os.makedirs('data', exist_ok=True)
N = 1000
pH = np.random.uniform(5,8,N)
N_pct = np.random.uniform(0.1,1.0,N)
P_ppm = np.random.uniform(10,60,N)
K_ppm = np.random.uniform(50,250,N)
moisture = np.random.uniform(10,40,N)
fert = (1.2 - N_pct)*80 + (50 - P_ppm)*0.8 + (250 - K_ppm)*0.5
df = pd.DataFrame({"pH":pH,"N":N_pct,"P":P_ppm,"K":K_ppm,"moisture":moisture,"fert":fert})
X = df[["pH","N","P","K","moisture"]]
y = df["fert"]
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X,y)
joblib.dump(model,"data/ml_model.joblib")
print("Model trained successfully → data/ml_model.joblib")
