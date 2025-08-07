

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime, timedelta
import sqlite3
import json
import os
from typing import Dict, List
import requests
import google.generativeai as genai
from dataclasses import dataclass, asdict
import uuid

app = Flask(__name__)
CORS(app)

# Favicon route
@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'),
                             'favicon.ico', mimetype='image/vnd.microsoft.icon')

# API Keys
GEMINI_API_KEY = "AIzaSyDW4BCGnID5zsxrjDX1DNu23-Fn4tkH_Hw"
ORS_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjYwNTQ2MTMyMWQ3YjQzOWZhYWFmMmQ5ZDhiMzI0ZWZhIiwiaCI6Im11cm11cjY0In0="
# Initialize Gemini AI"

# Initialize Gemini AI
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

# Database Models
@dataclass
class User:
    id: str
    email: str
    name: str
    created_at: str

@dataclass
class TravelPlan:
    id: str
    user_id: str
    destination: str
    budget: float
    duration: int
    interests: List[str]
    start_date: str
    end_date: str
    itinerary: Dict
    total_cost: float
    created_at: str
    updated_at: str

@dataclass
class Activity:
    id: str
    plan_id: str
    name: str
    description: str
    location: Dict
    cost: float
    duration: int
    category: str
    day: int
    time_slot: str

@dataclass
class Expense:
    id: str
    plan_id: str
    category: str
    amount: float
    description: str
    date: str
    created_at: str

# Database initialization
def init_db():
    conn = sqlite3.connect('travel_planner.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (...)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS travel_plans (...)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS activities (...)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS expenses (...)''')
    
    conn.commit()
    conn.close()

# Database helper functions
def get_db_connection():
    conn = sqlite3.connect('travel_planner.db')
    conn.row_factory = sqlite3.Row
    return conn

# AI Service for itinerary generation
class AIItineraryService:
    def __init__(self):
        self.model = model
    
    def generate_itinerary(self, destination: str, budget: float, duration: int, interests: List[str]) -> Dict:
        prompt = f"""Create a detailed travel itinerary for: ..."""
        # AI generation logic
        return json.loads(response_text)

# OpenRoute Services API Service
class OpenRouteService:
    def __init__(self):
        self.api_key = ORS_KEY
        self.base_url = "https://api.openrouteservice.org"
        self.headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
    
    def search_places(self, query: str, location: str = None, bbox: List[float] = None) -> List[Dict]:
        """Search for places using OpenRoute geocoding service"""
        # API call logic
        return places

# Initialize services
ai_service = AIItineraryService()
openroute_service = OpenRouteService()

# API Routes
@app.route('/')
def index():
    return jsonify({'message': 'AI Travel Planner API', 'version': '1.0.0', 'status': 'running'})

@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    user_id = str(uuid.uuid4())
    user = User(id=user_id, email=data['email'], name=data['name'], created_at=datetime.now().isoformat())
    
    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO users (id, email, name, created_at) VALUES (?, ?, ?, ?)', ...)
        conn.commit()
        return jsonify(asdict(user)), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'User  already exists'}), 400
    finally:
        conn.close()

# Additional API routes for travel plans, places, directions, etc.

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
