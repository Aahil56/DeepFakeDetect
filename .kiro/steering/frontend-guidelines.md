---
inclusion: fileMatch
fileMatchPattern: "{templates/**/*.html,static/**/*.js,static/**/*.css}"
---

# Frontend Development Guidelines

## File Structure
```
static/
├── css/
│   └── style.css           # Main app styles
├── index.js                # Detection page logic
├── landing-script.js       # Landing page interactions
├── landing-style.css       # Landing page styles
└── styles.css              # Additional styles

templates/
├── landing-index.html      # Landing/home page
└── index.html              # Detection interface
```

## Flask Template Integration

### Static Files
Always use Flask's `url_for()` function:
```html
<link rel="stylesheet" href="{{ url_for('static', filename='landing-style.css') }}">
<script src="{{ url_for('static', filename='landing-script.js') }}"></script>
<img src="{{ url_for('static', filename='images/logo.png') }}">
```

### Route Links
```html
<a href="{{ url_for('detect_deepfake_page') }}">Get Started</a>
<a href="{{ url_for('landing') }}">Home</a>
```

## JavaScript Standards

### File Upload Handling
- Support drag-and-drop
- Support click-to-upload
- Validate file types before upload
- Show loading indicators during processing
- Display results dynamically

### API Communication
```javascript
const formData = new FormData();
formData.append('file', file);

fetch('/detect', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => {
    // Handle response
})
.catch(error => {
    // Handle errors
});
```

### Result Display
- Show confidence score prominently
- Display donut chart for overall classification
- Show bar chart for key indicators
- Display radar chart for metrics
- Show heatmaps for face analysis
- Render AI-generated report with HTML formatting

## CSS Standards

### Responsive Design
- Use flexbox or grid for layouts
- Mobile-first approach
- Breakpoints for tablet and desktop
- Test on multiple screen sizes

### Color Scheme
- Primary: Purple tones (#6a0dad, #E0B0FF)
- Use consistent colors across pages
- Ensure good contrast for accessibility
- Support dark/light mode if applicable

### Animations
- Smooth transitions for interactions
- Loading spinners for async operations
- Fade-in effects for results
- Hover effects on interactive elements

## HTML Standards

### Semantic HTML
- Use proper heading hierarchy (h1, h2, h3)
- Use semantic tags (header, nav, section, footer)
- Add alt text to images
- Use aria labels for accessibility

### Forms
- Proper input types
- Required field validation
- Clear error messages
- Accessible labels

## Landing Page Components

### Navigation
- Logo/brand name
- Links to: Home, Features, Contact, FAQs
- Sticky header on scroll
- Mobile hamburger menu

### Sections
1. **Hero Section**: Main headline, CTA button, visual
2. **Features**: Grid of feature cards with icons
3. **Technologies**: Scrolling tech stack showcase
4. **Future Scope**: Timeline of development phases
5. **FAQs**: Accordion-style Q&A
6. **Contact**: Contact form
7. **Footer**: Copyright, institution info

### Interactive Elements
- FAQ accordion (expand/collapse)
- Smooth scroll to sections
- Form validation
- Hover effects on cards

## Detection Page Components

### Upload Area
- Drag-and-drop zone
- File input button
- Supported formats display
- File preview before upload

### Results Display
- Classification badge (Real/Fake)
- Confidence percentage
- Donut chart
- Bar chart for indicators
- Radar chart for metrics
- Face detection heatmaps
- AI-generated report

### Error Handling
- Show user-friendly error messages
- Provide retry options
- Clear error states visually

## Accessibility
- Keyboard navigation support
- Screen reader friendly
- Sufficient color contrast
- Focus indicators
- Alt text for images
- ARIA labels where needed

## Performance
- Minimize CSS/JS file sizes
- Lazy load images
- Optimize image formats
- Use CDN for external libraries
- Minimize DOM manipulations
