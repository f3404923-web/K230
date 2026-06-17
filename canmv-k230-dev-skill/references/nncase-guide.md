# NNCase 模型转换指南

## 概述

NNCase 将主流框架模型转换为 K230 KPU 可加载的 .kmodel 格式。

## 环境安装

pip install nncase nncase-toolkit
pip install onnx onnxruntime

## 基本转换流程 (Python API)

from nncase import NNCase

ncc = NNCase()
ncc.import_onnx_model("model.onnx")
ncc.set_input_shape([1, 3, 224, 224])
ncc.set_target("k230")
ncc.compile()
ncc.export("model.kmodel")

## 命令行工具

nncase -f onnx -i model.onnx -o model.kmodel --target k230 --input-layout NCHW

参数说明:
-f: 输入格式 (onnx/tflite/caffe/tensorflow)
-i: 输入模型路径
-o: 输出 kmodel 路径
--target: 目标芯片 (k230)
--input-layout: 输入排布 (NCHW/NHWC)

## 后量化 (int8)

ncc.set_quant_type("uint8")
ncc.set_calibration_dataset(dataset)

校准数据集: 100-500 张代表性图片

## 常见问题

1. 算子不支持: 复杂 RNN/Attention 需 CPU 回退
2. 输入大小限制: 建议不超过 640x640
3. 量化精度损失: int8 量化后精度可能下降
4. 多输出模型: 用 Pipe 接口匹配
