# code_archiver

## Overview
code_archiver is a Python tool that automates the process of cloning specified git repositories and transforming them into zip archives. It supports archiving multiple repositories via SSH and organizes the resulting zip files in a configurable location, optionally using the current date as a subfolder for organization.

## Features
- Clone multiple git repositories (SSH URLs)
- Zip each repository into an archive
- Store archives in a configurable location
- Optionally organize archives by date
- Robust cleanup of temporary files and folders

## Installation
This project uses [Poetry](https://python-poetry.org/) for dependency management and virtual environment setup.

   ```powershell
   poetry install --no-root
   ```

## Usage
1. Configure your repositories and archive location in `config/config.yaml`.
2. Run the tool:
   ```powershell
   poetry run python src/code_archiver.py
   ```

## Author
JVM
