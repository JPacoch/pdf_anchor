# PDF Bookmark and Named Destination Utility

This project provides a collection of Python scripts designed to manage PDF bookmarks and named destinations. It includes functionality to create named destinations based on bookmarks, inspect existing bookmarks and named destinations, and serve the resulting PDF files via a simple web server.

## Features

- **Create Named Destinations:** Automatically generate named destinations for each bookmark in a PDF file.
- **Inspect Bookmarks:** View the hierarchical structure of bookmarks in a PDF.
- **Inspect Named Destinations:** List all named destinations along with their page numbers and positions.
- **Serve PDF:** Host the processed PDF file using a lightweight Flask web server.

## Prerequisites

To run these scripts, you need Python 3 installed along with the following libraries:

- `PyPDF2`
- `pypdf`
- `Flask`

You can install the dependencies using pip:

```bash
pip install PyPDF2 pypdf Flask
```

## Directory Structure

The project relies on a specific directory structure for input and output files:

- `input/`: This directory should contain the source PDF file named `inputpdf.pdf`.
- `output/`: This directory will contain the processed PDF file named `test.pdf`.

Make sure to create these directories if they do not exist.

## Usage

### 1. Create Named Destinations (`nd_create.py`)

This script reads `input/inputpdf.pdf`, extracts its bookmarks, creates a named destination for each bookmark (using the bookmark title in lowercase), and saves the result to `output/test.pdf`.

**Steps:**
1. Ensure `input/inputpdf.pdf` exists.
2. Ensure the `output` directory exists.
3. Run the script:

```bash
python nd_create.py
```

### 2. Inspect Bookmarks (`check_bookmark.py`)

This script prints the bookmark structure of a PDF file. By default, it looks for `test.pdf` in the current directory.

**Usage:**

```bash
python check_bookmark.py
```

*Note: You may need to copy `output/test.pdf` to the root directory as `test.pdf` for this script to work, or modify the script to point to the correct file path.*

### 3. Inspect Named Destinations (`check_namedest.py`)

This script lists all named destinations in a PDF file, sorted by position. Like `check_bookmark.py`, it expects `test.pdf` in the current directory.

**Usage:**

```bash
python check_namedest.py
```

*Note: Similar to `check_bookmark.py`, ensure `test.pdf` is present in the current directory.*

### 4. Serve PDF (`host.py`)

This script starts a Flask web server to serve the processed PDF file located at `output/test.pdf`.

**Usage:**

```bash
python host.py
```

Once running, you can access the PDF at:
http://127.0.0.1:5000/pdf

## File Descriptions

- `nd_create.py`: Main script for processing the PDF and adding named destinations.
- `check_bookmark.py`: Utility script to visualize the bookmark tree.
- `check_namedest.py`: Utility script to list named destinations.
- `host.py`: Flask application to serve the output PDF.
