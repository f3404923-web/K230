# K230 Pedestrian Phone Detection

Behavior detection system for CANMV-K230 that detects pedestrians walking
while looking down at phones in stairwells and hallways.

## Project Structure

docs/
  PROJECT.md    - System architecture documentation
  PLAN.md       - Development plan (6 weeks)
src/
  main.py       - Entry point, main loop
  config.py     - Tunable parameters
  camera.py     - Camera capture (VICAP / sensor)
  detector.py   - Person detection (YOLOv5n KMODEL)
  pose.py       - Head pose analysis
  tracker.py    - Multi-target IOU tracking
  behavior.py   - State machine (IDLE/TRACKING/ALERT)
  voice.py      - Audio alert output
models/         - KMODEL files (not tracked in git)

## Quick Start

1. Convert YOLOv5n to KMODEL (see K230_training_scripts)
2. Copy KMODEL and src/*.py to TF card
3. Open CanMV IDE, connect to board, run main.py
