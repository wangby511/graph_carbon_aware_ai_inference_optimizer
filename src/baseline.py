def latency_first(tasks,devices):
 return {t.task_id:min(devices,key=lambda d:d['latency']*t.compute)['name'] for _,t in tasks.iterrows()}
