# License Plate Detection Improvements

## Problem
The system was not detecting license plates in uploaded videos.

## Root Causes
1. **Heuristic detection was too strict** - Only used simple contour detection with strict filters
2. **Not using YOLO for vehicle detection** - Couldn't narrow down search area
3. **Limited preprocessing** - Only one preprocessing method for OCR
4. **Processing too few frames** - Only every 3 seconds, might miss plates
5. **No error handling** - Errors in detection would stop processing

## Solutions Implemented

### 1. **Improved Detection Strategy**
- **Two-stage detection**: First detect vehicles using YOLO, then search for plates in vehicle regions
- **Multiple detection methods**: 
  - Canny edge detection with multiple thresholds
  - MSER (Maximally Stable Extremal Regions) for text regions
  - More lenient aspect ratio filters (1.5-6.0 instead of 2.0-5.5)
  - Minimum size reduced (40x10 instead of 50x15)

### 2. **Better OCR Preprocessing**
- **4 different preprocessing methods**:
  1. Resize + Denoise + OTSU threshold
  2. Adaptive threshold
  3. CLAHE (Contrast Limited Adaptive Histogram Equalization) + OTSU
  4. Simple resize (for clear images)
- **Tries all methods** and picks the best result
- **Better text validation**: Requires both letters and numbers

### 3. **Increased Frame Processing**
- Changed from **every 3 seconds** to **every 1 second**
- More chances to catch plates in video

### 4. **Error Handling**
- Added try-catch blocks around detection calls
- Errors logged but don't stop processing
- Continues to next frame if one fails

### 5. **Debug Endpoint**
- New `/api/test-detection` endpoint
- Upload a single image to test detection
- Returns:
  - Number of vehicles detected
  - Whether plate was detected
  - Plate text (if found)
  - Plate bounding box

## How to Use

### Test Detection on Single Image
```bash
curl -X POST "http://localhost:8000/api/test-detection" \
  -F "file=@test_image.jpg"
```

### Process Video (Improved)
The video processing now:
1. Detects vehicles first
2. Searches for plates in vehicle regions
3. Falls back to full-frame search if needed
4. Processes more frames (every 1 second)
5. Handles errors gracefully

## Expected Improvements

- **Better accuracy**: Vehicle-first approach narrows search area
- **More detections**: Processing more frames increases chances
- **More robust**: Multiple preprocessing methods handle different image conditions
- **Better error handling**: Won't crash on bad frames

## Testing Tips

1. **Test with single image first** using `/api/test-detection`
2. **Check video quality**: 
   - Clear, well-lit videos work best
   - Plates should be visible and readable
   - Avoid extreme angles or blur
3. **Try different videos**: Some formats/qualities work better than others
4. **Check backend logs**: Errors are printed to console

## If Still Not Detecting

1. **Video quality**: Ensure plates are clearly visible
2. **Lighting**: Good lighting improves detection
3. **Angle**: Front/rear views work better than side views
4. **Plate format**: Currently optimized for alphanumeric plates (letters + numbers)
5. **Consider custom training**: For specific plate formats, train a custom YOLO model

## Next Steps (Optional)

1. **Train custom YOLO model** on license plate dataset
2. **Add country-specific OCR** models
3. **Implement tracking** to follow plates across frames
4. **Add confidence thresholds** for filtering weak detections

---

**Note**: The improvements should significantly increase detection rates. If issues persist, check video quality and consider custom model training.

