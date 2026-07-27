import numpy as np
import pandas as pd

def generate_tasks(n=80,seed=42):
 r=np.random.default_rng(seed)
 return pd.DataFrame({'task_id':range(n),'compute':r.uniform(1,12,n),'priority':r.random(n)})
