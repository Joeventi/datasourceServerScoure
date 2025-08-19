#!/bin/bash
set -e

# Install main requirements
pip install --upgrade pip
pip install -r ./requirements.txt --upgrade-strategy only-if-needed

# Install common library requirements
pip install -r ./commonPyLib/requirements.txt --upgrade-strategy only-if-needed
pip install -r ./commonPyLib/requirements_cpu_torch.txt --upgrade-strategy only-if-needed
pip install -r ./commonPyLib/requirements_bb.txt --upgrade-strategy only-if-needed

# Run the main application
python main.py
