## Setup Instructions

### 1. Create Virtual Environment
```bash
python3 -m venv venv
```

### 2. Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 4. Run the Application
```bash
python3 main.py
```

## Visualizing the Database

To view the SQLite database in VS Code, install the **SQLite Viewer** extension:

1. Open VS Code Extensions (Cmd+Shift+X on macOS, Ctrl+Shift+X on Windows/Linux)
2. Search for "SQLite Viewer"
3. Install the extension by Florian Klampfer (`qwtel.sqlite-viewer`)
4. Click on the `products.db` file to view the data
