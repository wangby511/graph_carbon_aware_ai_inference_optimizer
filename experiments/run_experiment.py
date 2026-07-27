import sys
sys.path.append('src')
from data_generator import generate_tasks
from baseline import latency_first
from model import carbon_optimizer
from evaluation import evaluate

t=generate_tasks()
d=[{'name':'GPU','latency':.5,'energy':2,'carbon':3},{'name':'NPU','latency':.8,'energy':1,'carbon':1.5},{'name':'CPU','latency':1.5,'energy':.5,'carbon':.8}]
print(evaluate(t,latency_first(t,d),d))
print(evaluate(t,carbon_optimizer(t,d),d))
