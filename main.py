import os, shutil
os.makedirs('/output', exist_ok=True)
shutil.copy(os.path.join(os.path.dirname(__file__), 'cat.png'), '/output/entry.png')
