# Commands to Run the AI Perfume Expert System

## From Scratch Setup:

```bash
# 1. Navigate to the project directory
cd /Users/aayushsharda/Downloads/AI_Perfume_Expert_System

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Install dependencies (if not already installed)
pip install -r requirements.txt

# 4. Fix frozendict compatibility (for Python 3.13)
pip install --upgrade "frozendict>=2.4.0"

# 5. Run the Flask application
python app.py
```

## Access the Application:
- Open your browser and go to: **http://localhost:5001**

## To Stop the Server:
- Press `CTRL + C` in the terminal where the server is running

## If Port 5001 is Already in Use:

```bash
# Kill the process using port 5001
lsof -ti:5001 | xargs kill -9

# Then run the program again
python app.py
```

## Quick One-Line Start (after setup):
```bash
cd /Users/aayushsharda/Downloads/AI_Perfume_Expert_System && source venv/bin/activate && python app.py
```

