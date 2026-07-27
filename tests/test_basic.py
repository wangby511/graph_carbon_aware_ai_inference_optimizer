from src.data_generator import generate_tasks

def test_generation():
 assert len(generate_tasks(5))==5
