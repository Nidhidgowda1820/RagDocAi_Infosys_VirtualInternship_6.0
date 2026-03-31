import subprocess
import os

# Run Reflex in production mode
subprocess.Popen(
    ["reflex", "run", "--env", "prod", "--backend-only", "--port", "7860"],
    env=os.environ
)

# Keep process alive
import time
while True:
    time.sleep(1000)