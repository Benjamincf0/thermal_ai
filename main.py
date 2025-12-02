import numpy as np
import fnv
import fnv.reduce
import fnv.file
import sys
import os
import time
from pathlib import Path
import cv2

def main(path: Path):
	# Open the imager file
	im = fnv.file.ImagerFile(path)

	# Get the first frame
	(frame, eof) = im.first_frame_number(fnv.Preset.ANY)
	if frame is not None:
		im.get_frame(frame)
		frameInfo = im.frame_info
		imageRoi = im.rois[0]
		print("Image min:", imageRoi.min_value)
		print("Image max:", imageRoi.max_value)
		print("Image mean:", imageRoi.mean)
		print("Preset:", frameInfo.preset)
		print("Frame Number:", frameInfo.frame)
		print("Time:", frameInfo.time)

	# Get the first superframe
	(frame, eof) = im.first_frame_number(fnv.Preset.SUPERFRAME)
	if frame is not None:
		im.get_superframe(frame)
		frameInfo = im.frame_info
		imageRoi = im.rois[0]
		print("Image min:", imageRoi.min_value)
		print("Image max:", imageRoi.max_value)
		print("Image)
