#!/bin/bash
echo "Setting up HEIC to PNG converter for Mac/Linux..."
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
chmod +x run.sh
echo "Setup complete! Use ./run.sh to convert files."