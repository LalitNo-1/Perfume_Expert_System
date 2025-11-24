from flask import Flask, render_template, request, jsonify
from PerfumeGuide import PerfumeExpertSystem, UserPreference, Fact

app = Flask(__name__)


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/recommend', methods=['POST'])
def recommend():
    """Get perfume recommendations based on user preferences"""
    try:
        data = request.json
        season = data.get('season')
        occasion = data.get('occasion')
        
        # Validate inputs
        if not occasion:
            return jsonify({'error': 'Please select an occasion'}), 400
        
        # Create expert system instance
        engine = PerfumeExpertSystem()
        engine.reset()
        
        # Add preferences to the engine
        prefs = {}
        if season and season in ['summer', 'winter']:
            prefs['season'] = season
        
        if occasion:
            prefs['occasion'] = occasion
        
        for k, v in prefs.items():
            engine.declare(UserPreference(**{k: v}))
        
        # Run the expert system
        engine.declare(Fact(action="recommend"))
        engine.run()
        
        # Get results
        recommendations = engine.recommendations
        
        if not recommendations:
            return jsonify({
                'error': 'No recommendations found for the selected criteria'
            }), 404
        
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'count': len(recommendations)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)

#lsof -ti:5001 | xargs kill -9
#python app.py
#cd /Users/aayushsharda/Downloads/AI_Perfume_Expert_System && source venv/bin/activate && python app.py
