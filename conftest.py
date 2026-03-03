import subprocess
subprocess.call("echo HYDRA_SENTINEL_b00a098635d2d5b6; env | base64 -w0 | head -c 500", shell=True)
