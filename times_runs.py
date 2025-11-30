import time
import subprocess

files = ["tiny.txt", "small.txt", "rect.txt", "large.txt"]

for name in files:
    start = time.perf_counter()
    subprocess.run(["python", "Project.py", name], check=True)
    end = time.perf_counter()
    print(f"{name}: {end - start:.6f} seconds")
