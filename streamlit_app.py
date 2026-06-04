"""
Launcher for Streamlit Community Cloud.
Streamlit Cloud looks for `streamlit_app.py` by default. This file imports
and runs the existing `app.py` so no code duplication is necessary.
"""
from pathlib import Path
import sys

# Ensure project root is on sys.path
sys.path.insert(0, str(Path(__file__).parent))

# Importing `app` will execute the Streamlit app defined in `app.py`.
import app  # noqa: F401
