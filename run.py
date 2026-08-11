from pathlib import Path
from src.reasoner import run
for p in run(Path(__file__).parent/'data/readings.json',Path(__file__).parent/'artifacts'):print('Created',p)
