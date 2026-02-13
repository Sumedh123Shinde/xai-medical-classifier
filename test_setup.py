import torch
import torchvision
import numpy as np
import cv2
import matplotlib.pyplot as plt

print("PyTorch Version:", torch.__version__)
print("Torchvision Version:", torchvision.__version__)
print("NumPy Version:", np.__version__)
print("OpenCV Version:", cv2.__version__)

print("CUDA Available:", torch.cuda.is_available())

print("Setup Successful 🚀")