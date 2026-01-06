#!/bin/bash

# AI Architect Simulator - Run Script

# Get the directory of this script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Add the project directory to PYTHONPATH
export PYTHONPATH="$DIR:$PYTHONPATH"

# Run the CLI
python3 "$DIR/ui/cli.py"
