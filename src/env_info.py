import platform, os, psutil, sklearn, lightgbm, numpy, pandas

print("Python:", platform.python_version())
print("OS:", platform.platform())
print("CPU cores:", os.cpu_count())
print("RAM (GB):", round(psutil.virtual_memory().total / 1e9, 1))
print("numpy", numpy.__version__, "| pandas", pandas.__version__,
      "| sklearn", sklearn.__version__, "| lightgbm", lightgbm.__version__)
