import numpy as np
import sys

try:
    sys.path.append('..\\offmark-py\\src')
except:
    raise Exception("Error: offmark-py not found. You must clone the offmark-py repository in the same directory as the argos repository.")

from offmark.embed.dwt_dct_svd_encoder import DwtDctSvdEncoder
from offmark.generator.shuffler import Shuffler
from offmark.video.embedder import Embedder
from offmark.video.frame_reader import FileDecoder
from offmark.video.frame_writer import FileEncoder

from offmark.degenerator.de_shuffler import DeShuffler
from offmark.extract.dwt_dct_svd_decoder import DwtDctSvdDecoder
from offmark.video.extractor import Extractor
from offmark.video.frame_reader import FileDecoder

import os
import logging

from io import StringIO

from collections import Counter

from argos.services.cryptography_service import CryptographyService
from typing import Union

class OffmarkService():
    def __init__(self):
        pass
    
    def mark(self, video_path: str, payload_watermark: str, output_path: str):
        in_file = os.path.join(video_path)
        out_file = os.path.join(output_path)
        r = FileDecoder(in_file)
        w = FileEncoder(out_file, r.width, r.height, r.fps)
        
        payload = np.array([int(b) for char in payload_watermark for b in format(ord(char), '08b')])
        
        # Initialize Frame Embedder
        frame_embedder = DwtDctSvdEncoder()
        capacity = frame_embedder.wm_capacity((r.height, r.width, 3))

        # Initialize Generator
        generator = Shuffler(key=0)
        wm = generator.generate_wm(payload, capacity)
        frame_embedder.read_wm(wm)

        # Start watermarking and transcoding
        # TODO properly preserve the original video encoding and container
        video_embedder = Embedder(r, frame_embedder, w)
        video_embedder.start()
    
    def detect(self, video_path: str, payload_watermark: str) -> tuple[str, str]:
        def arrays_mode(arrays_list: list) -> np.array:
            arrays = np.array(arrays_list)
            mode_result = []
            for col in arrays.T:  # Transpose to iterate over columns
                counter = Counter(col)
                mode_result.append(counter.most_common(1)[0][0])
            return np.array(mode_result)
        
        def convert_binary_to_string(binary_array: np.array) -> str:
            return ''.join([chr(int(''.join([str(b) for b in byte]), 2)) for byte in np.split(binary_array, len(binary_array) / 8)])
         
        in_file = video_path
        
        payload = np.array([int(b) for char in payload_watermark for b in format(ord(char), '08b')])
        
        print("Payload: ", payload)

        r = FileDecoder(in_file)

        degenerator = DeShuffler(key=0)
        degenerator.set_shape(payload.shape)

        frame_extractor = DwtDctSvdDecoder()

        video_extractor = Extractor(r, frame_extractor, degenerator)
        log_capture_string = self.start_logging_capture("offmark.video.extractor")
        video_extractor.start()
        
        frames_reads = video_extractor.get_frames_reads()
        detection_result = arrays_mode(frames_reads)
        string_output = convert_binary_to_string(detection_result)
        
        logs = log_capture_string.getvalue()
        log_capture_string.close()
        
        return string_output, logs
    
    def detect_encrypted_id_frames(self, video_path: str, payload_watermark: str) -> tuple[str, str]:
        def try_to_get_id_in_any_frame(arrays_list: list) -> Union[int, None]:
            criptography_service = CryptographyService()
            arrays = np.array(arrays_list)
            id = None
            for read_array in arrays:
                string_array = convert_binary_to_string(read_array)
                if all(ord(c) < 128 for c in string_array):
                    try:
                        id = criptography_service.decrypt_id(str(string_array))
                        break
                    except:
                        pass
            return id
        
        def convert_binary_to_string(binary_array: np.array) -> str:
            return ''.join([chr(int(''.join([str(b) for b in byte]), 2)) for byte in np.split(binary_array, len(binary_array) / 8)])
         
        in_file = video_path
        
        payload = np.array([int(b) for char in payload_watermark for b in format(ord(char), '08b')])
        
        r = FileDecoder(in_file)

        degenerator = DeShuffler(key=0)
        degenerator.set_shape(payload.shape)

        frame_extractor = DwtDctSvdDecoder()

        video_extractor = Extractor(r, frame_extractor, degenerator)
        log_capture_string = self.start_logging_capture("offmark.video.extractor")
        video_extractor.start()
        
        frames_reads = video_extractor.get_frames_reads()
        id = try_to_get_id_in_any_frame(frames_reads)
        
        logs = log_capture_string.getvalue()
        log_capture_string.close()
        
        return id, logs
    
    def start_logging_capture(self, module_name: str):
        logger = logging.getLogger(module_name)
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s %(levelname)s %(name)s  %(message)s')
        
        log_capture_string = StringIO()
        ch = logging.StreamHandler(log_capture_string)
        ch.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s %(levelname)s %(name)s  %(message)s')
        ch.setFormatter(formatter)
        
        for handler in logger.handlers[:]:
            logger.root.removeHandler(handler)

        logger.addHandler(ch)
        return log_capture_string
    