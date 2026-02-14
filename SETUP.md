# 🚀 Setup Instructions

## Prerequisites

You need Python 3.8+ installed. Check with:
```bash
python --version
```

## Installation Options

### Option 1: Using pip (Recommended)
```bash
pip install -r requirements.txt
```

### Option 2: Using python -m pip
```bash
python -m pip install -r requirements.txt
```

### Option 3: Manual Installation
```bash
pip install streamlit==1.31.0
pip install pandas==2.2.0
pip install numpy==1.26.3
```

### Option 4: Using conda
```bash
conda install streamlit pandas numpy
```

## Running the Application

### Windows
```bash
run.bat
```

Or manually:
```bash
streamlit run app.py
```

### Mac/Linux
```bash
chmod +x run.sh
./run.sh
```

Or manually:
```bash
streamlit run app.py
```

## Verify Installation

Run the test suite:
```bash
python test_system.py
```

You should see:
```
✅ ALL TESTS PASSED
System is ready for demo!
```

## Troubleshooting

### "pip not found"
Install pip first:
```bash
python -m ensurepip --upgrade
```

### "streamlit not found"
Make sure you're in the correct directory and dependencies are installed:
```bash
cd path/to/utp
pip install streamlit pandas numpy
```

### Port already in use
Streamlit uses port 8501 by default. If it's in use:
```bash
streamlit run app.py --server.port 8502
```

### Import errors
Ensure all dependencies are installed:
```bash
pip list | grep -E "streamlit|pandas|numpy"
```

## Quick Test Without Installation

If you can't install dependencies right now, you can still review the code:
- `app.py` - Main UI
- `triage_engine.py` - Scoring logic
- `mass_casualty.py` - Survival optimization
- `action_generator.py` - Clinical actions
- `fortress_mode.py` - Fallback system

## System Requirements

- Python 3.8 or higher
- 100MB disk space
- 512MB RAM minimum
- No internet required (runs offline)
- No GPU required
- Works on Windows, Mac, Linux

## First Run

1. Install dependencies (see above)
2. Run `streamlit run app.py`
3. Browser opens automatically to http://localhost:8501
4. Click "STEMI Case" in sidebar to test
5. Try "Simulate AI Failure" to see Fortress mode
6. Switch to "Mass Casualty" mode and generate patients

## Demo Preparation

Before your demo:
1. ✅ Install all dependencies
2. ✅ Run `python test_system.py` to verify
3. ✅ Start the app: `streamlit run app.py`
4. ✅ Test all three demo buttons
5. ✅ Practice the 60-second script (see DEMO_SCRIPT.md)
6. ✅ Have backup: keep app running, don't close browser

## Performance Notes

- First load: ~2-3 seconds
- Patient analysis: <1 second
- Mass casualty (20 patients): <1 second
- Mass casualty (50 patients): ~1-2 seconds

All processing is local - no API calls, no network latency.
