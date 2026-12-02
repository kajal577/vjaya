
# AI Industrial Defect Detection - Models

This directory stores compiled Hailo AI models.

## Required model

defect_detection.hef

## Model requirements

The model must:

1. Support Hailo-8L.
2. Accept RGB images.
3. Use a 640 x 640 input resolution for the current
   inference configuration.
4. Detect industrial surface defects.
5. Provide detection outputs that can be decoded
   into class labels, confidence scores and bounding boxes.

## Suggested defect classes

- Scratch
- Crack
- Dent
- Hole
- Corrosion
- Surface Stain
- Deformation

## Important

A .hef file is a compiled Hailo model.

It cannot be replaced with an arbitrary ONNX, TensorFlow
or PyTorch model.

The model must be compiled for the target Hailo device
using a compatible Hailo toolchain.

The output decoder in detection/defect_detector.py
must match the selected model architecture.

Do not rename an unrelated HEF model and assume that
it will perform industrial defect detection.
