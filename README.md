# AI Perfume Expert System

## Project Overview
A rule-based expert system that recommends perfumes based on user preferences using forward-chaining inference.

## Technologies Used
- Python 3.9+
- Experta (Expert Systems library)
- RETE Algorithm for pattern matching

## Features
- Interactive questionnaire interface
- Expert rules for recommendation
- Detailed fragrance analysis
- Explanation system for recommendations
- Support for multiple preference criteria

## Setup Instructions

### 1. Create a Virtual Environment
```bash
python3 -m venv venv
```

### 2. Activate the Virtual Environment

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
pip install -r requirements.txt
```

## Usage

### Web App (Recommended)

Start the Flask web server:

```bash
# Make sure you're in the project directory and venv is activated
source venv/bin/activate
python app.py
```

Then open your browser and navigate to:
```
http://localhost:5001
```

#### Features:
- **Manual Selection**: Choose your season and occasion to get personalized recommendations
- **Calendar Sync**: Click "Sync with Calendar" to automatically get recommendations based on your upcoming calendar events
  - The system analyzes your calendar events and suggests perfumes for meetings, parties, dates, etc.
  - Automatically detects season based on current date
  - Keywords analyzed: meeting → office, party → party, date/dinner → date, wedding → wedding, gym → sport, etc.

### Command Line Interface

To run the Perfume Expert System in the terminal:

```bash
python PerfumeGuide.py
```

The system will prompt you for:
- **Season**: Choose between `summer` or `winter`
- **Occasion**: Choose from:
  - `daily` - For everyday wear
  - `office` - For professional settings
  - `evening` - For evening events
  - `party` - For parties and nightlife
  - `date` - For romantic occasions
  - `wedding` - For special events
  - `sport` - For athletic activities
  - `signature` - For your signature scent

The system will then provide personalized perfume recommendations with:
- Perfume name and price tier (Luxury, Mid-range, Affordable)
- Fragrance family
- Key notes
- Explanation for why it's recommended