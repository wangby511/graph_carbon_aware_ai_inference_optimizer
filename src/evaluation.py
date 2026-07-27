def evaluate(tasks,a,devices):
 m={d['name']:d for d in devices}; l=e=c=0
 for _,t in tasks.iterrows():
  d=m[a[t.task_id]]; l+=d['latency']*t.compute; e+=d['energy']*t.compute; c+=d['carbon']*t.compute
 n=len(tasks)
 return {'latency':l/n,'energy':e/n,'carbon':c/n}
