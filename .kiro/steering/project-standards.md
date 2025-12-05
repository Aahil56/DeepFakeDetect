---
inclusion: always
---

# DeepFake Detection Project Standards

## Project Overview
This is a Flask-based web application for detecting deepfake images and videos using an ensemble of EfficientNet-B7 deep learning models. The application provides detailed analysis reports, visualizations, and heatmaps to help users verify media authenticity.

## Technology Stack
- **Backend**: Flask (Python)
- **ML Framework**: PyTorch with timm library
- **Computer Vision**: OpenCV, PIL
- **AI Reports**: Google Gemini API
- **Visualization**: Matplotlib, Plotly
- **Frontend**: HTML5, CSS3, Vanilla JavaScript

## Code Standards

### Python Code Style
- Follow PEP 8 conventions
- Use meaningful variable names (e.g., `is_deepfake`, `confidence_score`)
- Add docstrings to functions explaining parameters and return values
- Use type hints where appropriate
- Handle exceptions gracefully with try-except blocks
- Log errors using Python's logging module

### Flask Application Structure
- Keep route handlers in `app.py`
- Separate model logic in `deepfake_model.py`
- Use environment variables for sensitive data (API keys, secrets)
- Always load `.env` file using `python-dotenv`
- Return proper HTTP status codes (200, 400, 500)
- Use `jsonify()` for JSON responses

### Model Handling
- Models are loaded once at startup to avoid repeated loading
- Use `torch.no_grad()` context for inference to save memory
- Process video frames at intervals (every 30th frame) for efficiency
- Ensemble predictions should average results from all 7 models
- Image preprocessing: resize to 380x380, normalize with ImageNet stats

### Frontend Standards
- Use Flask's `url_for()` for static files and routes
- Keep JavaScript in separate files under `static/`
- Use CSS files under `static/css/`
- Templates go in `templates/` directory
- Maintain responsive design for mobile compatibility

### Security & Privacy
- Never commit API keys to version control
- Use `.env` file for sensitive configuration
- Validate file uploads (check extensions, file size)
- Clean up temporary files after processing
- Don't store uploaded media permanently

## File Organization
```
├── app.py                  # Main Flask application
├── deepfake_model.py       # Model loading and inference
├── train.py                # Training scripts
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not in git)
├── models/                 # Pre-trained face detection models
├── weights/                # DeepFake classifier weights
├── static/                 # CSS, JS, images
├── templates/              # HTML templates
└── kaggle_dataset/         # Training/demo data
```

## Common Tasks

### Adding New Features
1. Update route handlers in `app.py`
2. Add corresponding frontend logic in `static/index.js`
3. Update templates if UI changes needed
4. Test with both images and videos
5. Handle errors gracefully

### Modifying Detection Logic
1. Changes go in `deepfake_model.py` or `app.py`
2. Maintain backward compatibility with existing weights
3. Test with sample images from `images/` folder
4. Update confidence calculation if needed

### UI Changes
1. HTML templates in `templates/`
2. Styles in `static/css/style.css` or `static/landing-style.css`
3. JavaScript in `static/index.js` or `static/landing-script.js`
4. Use Flask's `url_for()` for all asset references

## Testing
- Test with various image formats (PNG, JPG, JPEG, GIF)
- Test with video formats (MP4, AVI, MOV)
- Verify face detection works on different face angles
- Check that heatmaps generate correctly
- Ensure Gemini API fallback works when API fails

## Performance Considerations
- Use ThreadPoolExecutor for concurrent tasks (report generation, chart creation)
- Process video frames selectively (not every frame)
- Cache model weights in memory
- Use efficient image transformations
- Minimize API calls to Gemini

## Error Handling
- Always wrap file operations in try-except
- Provide meaningful error messages to users
- Log detailed errors server-side
- Return appropriate HTTP status codes
- Have fallback content when AI generation fails
