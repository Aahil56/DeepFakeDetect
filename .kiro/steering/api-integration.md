---
inclusion: fileMatch
fileMatchPattern: "**/app.py"
---

# API Integration Guidelines

## Google Gemini API

### Configuration
```python
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
genai.configure(api_key=api_key)
```

### Model Selection Strategy
The application tries multiple Gemini models in order of preference:
1. `gemini-2.5-pro`
2. `gemini-2.5-flash`
3. `gemini-flash-latest`
4. `gemini-pro-latest`
5. `gemini-1.5-pro`
6. `gemini-1.5-flash`

### Report Generation
- **Purpose**: Generate detailed analysis reports for deepfake detection results
- **Input**: Classification result (real/deepfake), confidence score, media type
- **Output**: Structured HTML report with highlighted key terms

### Prompt Structure
The prompt should request:
- Introduction with classification and confidence
- Summary of findings
- Confidence analysis
- Key indicators with numerical scores (0-1)
- Interpretation of results

### HTML Highlighting
Reports should wrap important terms in span tags:
- `.highlight-classification` - real/deepfake labels
- `.highlight-confidence` - confidence scores
- `.highlight-indicator` - key indicators and scores
- `.highlight-finding` - important findings
- `.highlight-technical` - technical terms

### Error Handling
Always provide a fallback report if API fails:
```python
try:
    # Try Gemini API
    response = model.generate_content(prompt)
    report_text = response.text
except Exception as e:
    # Fallback to basic report
    report_text = f"""Basic report with default values..."""
```

### Score Extraction
Extract numerical scores from the report using regex:
```python
def extract_scores(report):
    # Look for patterns like "Image Quality: 0.7"
    # Default to 0.5 if not found
    # Ensure scores are between 0 and 1
```

### Best Practices
- Log API errors for debugging
- Don't expose API keys in responses
- Cache reports if same file analyzed multiple times
- Set reasonable timeouts for API calls
- Monitor API usage and quotas
- Use ThreadPoolExecutor for concurrent API calls

### Rate Limiting
- Be aware of Gemini API rate limits
- Implement retry logic with exponential backoff if needed
- Consider queueing requests during high traffic

### Testing API Integration
- Test with valid API key
- Test with invalid/expired API key (should fallback)
- Test with network errors (should fallback)
- Verify HTML highlighting works correctly
- Check score extraction accuracy
