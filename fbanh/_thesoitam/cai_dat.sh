#!/bin/bash
# Chay trong ban chep NGOAI repo cua thu muc nay
pip install -q --break-system-packages soundfile scipy onnxruntime opencv-python-headless pillow 2>&1 | grep -v -iE 'warn|depend'
python3 -m venv v1 && v1/bin/pip install -q "vieneu==3.9.0" "tokenizers<0.23" soundfile numpy faster-whisper
mkdir -p dm; [ -s dm/d.onnx ] || curl -sL -o dm/d.onnx https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx
