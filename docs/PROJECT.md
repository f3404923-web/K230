# Pedestrian Phone Detection System for K230

## Overview

Behavior detection system for CANMV-K230 that detects people walking
while looking down at phones in stairwells and hallways, with voice alerts.

## Architecture

Camera (CSI/DVP) -> VICAP -> YOLOv5n (person detection)
                              |
                              v
                         Head ROI crop
                              |
                              v
                    MobileNetV2 (head pose)
                              |
                     +--------+--------+
                     |                 |
                normal(0)       looking_down(1)
                     |                 |
                     v                 v
                IDLE/TRACK         COUNT >= N
                                      |
                                      v
                                 AO -> Speaker (voice alert)

## Two-stage AI Pipeline

| Stage | Model | Input | Output | Purpose |
|-------|-------|-------|--------|---------|
| 1 | YOLOv5n -> KMODEL | 640x480 RGB | person bbox | Detect people |
| 2 | MobileNetV2 -> KMODEL | 64x64 head ROI | normal/looking_down | Head pose |

Alternative: geometric approximation (face box position) as zero-training fallback.

## Key Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| HEAD_DOWN_THRESHOLD | 20 frames | Consecutive looking_down before alert |
| COOLDOWN | 30s | Per-person alert cooldown |
| CONF_THRESHOLD | 0.5 | Detection confidence |
| FRAME_RATE | 15 fps | Normal frame rate |
| IDLE_FRAME_SKIP | 3 | Frame skip when no person |

## Software Modules

camera.py - Sensor init, frame capture
detector.py - YOLOv5n KMODEL load + inference
pose.py - Head ROI crop + pose classification
tracker.py - IOU-based multi-target tracking
state_machine.py - IDLE/TRACKING/ALERT
voice.py - Audio playback via AO / I2S
config.py - Tunable parameters

## References

K230 Docs: github.com/kendryte/k230_docs
K230 SDK: github.com/kendryte/k230_sdk
K230 Training: github.com/kendryte/K230_training_scripts
CANMV: github.com/kendryte/canmv
