import os
import cv2
import torch
import torchvision.transforms as transforms
import torchvision.utils as vutils
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

class CMUAWatermarkService():
    def __init__(self):
        self.perturbation_file_path = '..\\CMUA-Argos\\perturbation.pt'

    def apply_perturbation_to_video(self, input_video_path: str, output_video_path:str = None):
        # Load perturbation tensor
        if os.path.exists(self.perturbation_file_path):
            perturbation_tensor = torch.load(self.perturbation_file_path, map_location=torch.device('cpu'))
            print(f"Perturbation loaded from {self.perturbation_file_path}")
        else:
            raise FileNotFoundError(f"Perturbation file {self.perturbation_file_path} not found.")
        
        # Load the input video
        video_capture = cv2.VideoCapture(input_video_path)
        if not video_capture.isOpened():
            raise IOError(f"Error opening video file {input_video_path}")

        # Get video properties
        frame_width = int(video_capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        frame_rate = int(video_capture.get(cv2.CAP_PROP_FPS))

        # Prepare perturbation tensor
        perturbation_tensor = perturbation_tensor.to('cpu').clamp(-1, 1)
        perturbation_np = perturbation_tensor.squeeze().permute(1, 2, 0).numpy()  # HWC format

        # Resize perturbation to match video resolution
        perturbation_resized = cv2.resize(
            perturbation_np,
            (frame_width, frame_height),
            interpolation=cv2.INTER_LINEAR
        )

        # Save just the perturbation
        perturbation_only = perturbation_tensor

        # Ensure that the perturbation values are clamped between -1 and 1
        perturbation_only = torch.clamp(perturbation_only, min=-1.0, max=1.0)

        # Normalize perturbation for pixel range (0-255)
        perturbation_resized = ((perturbation_resized + 1) * 127.5).astype(np.uint8)

        # Define codec and initialize VideoWriter for MP4
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_video_path, fourcc, frame_rate, (frame_width, frame_height))
        
        while True:
            ret, frame = video_capture.read()
            if not ret:
                break

            # Convert frame to float32 and normalize
            frame_float = frame.astype(np.float32) / 255.0 * 2 - 1
            # Apply perturbation (clamping to valid pixel range)
            frame_with_perturbation = frame_float + (perturbation_resized / 127.5 - 1)
            frame_with_perturbation = np.clip(frame_with_perturbation, -1, 1)

            # Convert back to uint8
            frame_output = ((frame_with_perturbation + 1) * 127.5).astype(np.uint8)

            # Write frame to output video
            out.write(frame_output)

        # Release resources
        video_capture.release()
        out.release()