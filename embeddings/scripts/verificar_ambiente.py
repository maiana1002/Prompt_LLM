import sys
import pandas as pd
import numpy as np
import openpyxl
import torch
import sentence_transformers

print("Python:", sys.version)
print("pandas:", pd.__version__)
print("numpy:", np.__version__)
print("openpyxl:", openpyxl.__version__)
print("torch:", torch.__version__)
print("sentence-transformers:", sentence_transformers.__version__)
print("CUDA disponivel:", torch.cuda.is_available())