# Development Plan

## Phase 1: Environment Setup (Week 1)
- Install K230 SDK / CanMV toolchain
- Set up nncase (pip install nncase)
- Run existing AI demos (distraction_reminder, bytetrack)
- Verify camera + display works on hardware

## Phase 2: Model Preparation (Week 2)
- Train or obtain YOLOv5n for person detection
- Convert to KMODEL via nncase (ONNX -> int8 -> kmodel)
- Train MobileNetV2 for head pose (or geometric approx)
- Validate model accuracy on K230

## Phase 3: Core Pipeline (Week 3)
- Camera capture module (VICAP / sensor)
- Person detection inference
- Head ROI cropping + pose classification
- Multi-target tracker (IOU-based)
- Integrate two-stage pipeline end-to-end

## Phase 4: Behavior Analysis (Week 4)
- State machine (IDLE/TRACKING/ALERT)
- Per-person head-down counting
- Alert cooldown mechanism
- Audio output module (AO / I2S)
- Record alert WAV files

## Phase 5: Deployment & Testing (Week 5)
- Install at staircase/hallway test location
- Tune thresholds
- Test multi-person and low-light conditions
- Performance optimization (frame rate, power)

## Phase 6: Polish (Week 6)
- Event logging
- Optional: remote monitoring via WiFi+MQTT
- User documentation
- Final validation
