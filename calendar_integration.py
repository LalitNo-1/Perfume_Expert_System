"""
Calendar Integration Module
Analyzes calendar events to automatically determine perfume recommendations
"""
import subprocess
import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional


def get_macos_calendar_events(hours_ahead: int = 48) -> List[Dict]:
    """
    Fetch calendar events from macOS Calendar app using icalBuddy or native export
    
    Args:
        hours_ahead: How many hours in the future to fetch events (default 48)
    
    Returns:
        List of calendar events with title, start time, and end time
    """
    events = []
    
    try:
        # Use calexport or icalBuddy if available
        # First, try using the calendar export command
        result = subprocess.run(
            ['icalbuddy', '-ec', '-nrd', '-n', f'+{hours_ahead}h'],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            events = parse_icalbuddy_output(result.stdout)
        else:
            # Fallback: try using the calendar export approach
            try:
                export_file = f'/tmp/calendar_export_{datetime.now().timestamp()}.ics'
                subprocess.run(['cal', 'export', export_file], check=False)
                
                with open(export_file, 'r') as f:
                    events = parse_ics_file(f.read())
            except:
                pass
    
    except FileNotFoundError:
        # icalBuddy not installed, try alternative methods
        pass
    
    return events


def parse_icalbuddy_output(output: str) -> List[Dict]:
    """Parse icalBuddy output format"""
    events = []
    lines = output.strip().split('\n')
    
    for line in lines:
        if not line.strip():
            continue
            
        # Parse format: "• Event Title at 10:00 AM"
        match = re.match(r'^•\s+(.+?)\s+at\s+(.+)', line)
        if match:
            events.append({
                'title': match.group(1).strip(),
                'time': match.group(2).strip(),
                'type': analyze_event_type(match.group(1))
            })
    
    return events


def parse_ics_file(content: str) -> List[Dict]:
    """Parse .ics calendar file content"""
    from icalendar import Calendar
    from dateutil import parser
    
    try:
        cal = Calendar.from_ical(content)
        events = []
        
        for component in cal.walk():
            if component.name == "VEVENT":
                summary = str(component.get('summary', ''))
                dtstart = component.get('dtstart')
                
                if dtstart:
                    start_time = dtstart.dt
                    if isinstance(start_time, datetime):
                        events.append({
                            'title': summary,
                            'start': start_time,
                            'type': analyze_event_type(summary)
                        })
        
        return events
    except:
        return []


def analyze_event_type(event_title: str) -> str:
    """
    Analyze event title to determine occasion type
    
    Args:
        event_title: Calendar event title
    
    Returns:
        Occasion type: office, party, date, wedding, sport, evening, daily, or signature
    """
    title_lower = event_title.lower()
    
    # Office/Work events
    office_keywords = ['meeting', 'office', 'conference', 'presentation', 'client', 
                      'work', 'team', 'manager', 'interview', 'business']
    if any(keyword in title_lower for keyword in office_keywords):
        return 'office'
    
    # Party events
    party_keywords = ['party', 'celebration', 'birthday', 'farewell', 'reunion', 
                     'celebration', 'festival', 'concert', 'night']
    if any(keyword in title_lower for keyword in party_keywords):
        return 'party'
    
    # Date events
    date_keywords = ['date', 'dinner', 'lunch', 'romantic', 'girlfriend', 'boyfriend', 
                    'partner', 'anniversary']
    if any(keyword in title_lower for keyword in date_keywords):
        return 'date'
    
    # Wedding events
    wedding_keywords = ['wedding', 'marriage', 'reception', 'ceremony']
    if any(keyword in title_lower for keyword in wedding_keywords):
        return 'wedding'
    
    # Sport events
    sport_keywords = ['gym', 'workout', 'running', 'sport', 'fitness', 'exercise', 
                     'training', 'match', 'game']
    if any(keyword in title_lower for keyword in sport_keywords):
        return 'sport'
    
    # Evening events (typically starts after 6 PM)
    evening_keywords = ['dinner', 'evening', 'night', 'cocktail', 'gala', 'show']
    if any(keyword in title_lower for keyword in evening_keywords):
        return 'evening'
    
    # Default to daily
    return 'daily'


def get_current_season() -> str:
    """Determine current season based on month"""
    month = datetime.now().month
    
    # Summer: June, July, August
    if month in [6, 7, 8]:
        return 'summer'
    # Winter: December, January, February
    elif month in [12, 1, 2]:
        return 'winter'
    # Spring: March, April, May
    elif month in [3, 4, 5]:
        return 'summer'  # Default to summer for spring
    # Fall: September, October, November
    else:
        return 'winter'  # Default to winter for fall


def get_calendar_recommendations() -> Dict:
    """
    Get perfume recommendations based on upcoming calendar events
    
    Returns:
        Dictionary with recommendations and event analysis
    """
    events = get_macos_calendar_events(hours_ahead=48)
    
    if not events:
        return {
            'error': 'No upcoming events found in calendar',
            'recommendations': [],
            'events': []
        }
    
    # Group events by occasion type
    occasion_counts = {}
    for event in events:
        occasion = event.get('type', 'daily')
        occasion_counts[occasion] = occasion_counts.get(occasion, 0) + 1
    
    # Get most common occasion
    primary_occasion = max(occasion_counts, key=occasion_counts.get) if occasion_counts else 'daily'
    current_season = get_current_season()
    
    return {
        'success': True,
        'primary_occasion': primary_occasion,
        'season': current_season,
        'events_found': len(events),
        'event_types': occasion_counts,
        'events': events[:5]  # Return first 5 events
    }
