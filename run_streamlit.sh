#!/bin/bash

# AI Architect Simulator - Run Streamlit Web App

# Get the directory of this script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Add the project directory to PYTHONPATH
export PYTHONPATH="$DIR:$PYTHONPATH"

# Run Streamlit
streamlit run "$DIR/ui/streamlit_app.py"
