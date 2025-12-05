---
inclusion: fileMatch
fileMatchPattern: "**/*model*.py"
---

# Machine Learning Model Guidelines

## Model Architecture
This project uses an ensemble of 7 EfficientNet-B7 models trained on deepfake detection. Each model provides a prediction, and the ensemble averages these predictions for the final result.

## Model Files
- **Location**: `weights/` directory
- **Format**: PyTorch state dict files
- **Naming**: `final_[ID]_DeepFakeClassifier_tf_efficientnet_b7_ns_0_[score]`
- **Count**: 7 models in the ensemble

## Loading Models
```python
# Load ensemble at startup, not per request
model = load_ensemble_model(weight_paths)

# Use torch.no_grad() for inference
with torch.no_grad():
    output = model(img_tensor)
    prediction = torch.sigmoid(output).item()
```

## Image Preprocessing
```python
transform = transforms.Compose([
    transforms.Resize((380, 380)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                       std=[0.229, 0.224, 0.225]),
])
```

## Prediction Interpretation
- **Output**: Sigmoid probability (0 to 1)
- **Threshold**: 0.5 (>0.5 = deepfake, ≤0.5 = real)
- **Confidence**: 
  - If deepfake: confidence = prediction
  - If real: confidence = 1 - prediction

## Video Processing
- Process every 30th frame to balance speed and accuracy
- Average predictions across all processed frames
- Use OpenCV for video frame extraction
- Release video capture after processing

## Face Detection
- Use OpenCV's Haar Cascade for face detection
- Generate multiple heatmaps:
  - Face region heatmap
  - Facial landmark heatmap
  - Attention/edge detection heatmap
- Fallback gracefully if no faces detected

## Model Modifications
When modifying model code:
1. Ensure compatibility with existing weight files
2. Maintain the ensemble structure (7 models)
3. Keep preprocessing consistent (380x380, ImageNet normalization)
4. Test with known fake and real samples
5. Verify memory usage doesn't spike

## Performance Tips
- Load models once at application startup
- Use GPU if available: `model.to(device)`
- Batch process multiple frames if needed
- Use `torch.no_grad()` to disable gradient computation
- Consider model quantization for faster inference

## Common Issues
- **Out of Memory**: Reduce batch size or frame sampling rate
- **Slow Inference**: Check if GPU is being used
- **Poor Accuracy**: Verify preprocessing matches training
- **Model Load Errors**: Check weight file paths and format
