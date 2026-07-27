def carbon_optimizer(tasks,devices):
 out={}
 for _,t in tasks.iterrows():
  out[t.task_id]=min([(d['latency']*t.compute+0.5*d['energy']*t.compute+d['carbon']*t.compute,d['name']) for d in devices])[1]
 return out
