#!/usr/bin/env python3
"""Convert ONNX/TFLite model to K230 KMODEL using nncase.

Usage:
    python convert_to_kmodel.py --model yolov5n.onnx --output person_det.kmodel

Requirements:
    pip install nncase onnx onnxruntime
"""
import argparse
import nncase  # Note: double "n"

def convert(args):
    compile_options = nncase.CompileOptions()
    compile_options.target = "k230"
    compile_options.input_layout = "NCHW"
    compile_options.output_layout = "NCHW"
    compile_options.preprocess = True
    compile_options.input_type = "uint8"
    compile_options.input_range = [0, 255]
    compile_options.mean = [0, 0, 0]
    compile_options.std = [1, 1, 1]
    compile_options.input_shape = [1, 3, args.height, args.width]

    compiler = nncase.Compiler(compile_options)

    model_options = nncase.ImportOptions()
    if args.format == "onnx":
        compiler.import_onnx(model_options, args.model)
    elif args.format == "tflite":
        compiler.import_tflite(model_options, args.model)
    else:
        raise ValueError(f"Unsupported format: {args.format}")

    compiler.compile()
    kmodel = compiler.gencode()
    with open(args.output, "wb") as f:
        f.write(kmodel)
    print(f"[OK] Converted {args.model} -> {args.output}")
    print(f"     Size: {len(kmodel) / 1024:.1f} KB")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Input model (onnx/tflite)")
    parser.add_argument("--output", required=True, help="Output kmodel path")
    parser.add_argument("--format", default="onnx", choices=["onnx", "tflite"])
    parser.add_argument("--width", type=int, default=640, help="Input width")
    parser.add_argument("--height", type=int, default=480, help="Input height")
    args = parser.parse_args()
    convert(args)
