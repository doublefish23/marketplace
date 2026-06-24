from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Simple in-memory database
DATA_FILE = 'data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {'ads': [], 'offers': [], 'users': []}

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Initialize data file if it doesn't exist
if not os.path.exists(DATA_FILE):
    save_data({'ads': [], 'offers': [], 'users': []})

@app.route('/api/ads', methods=['GET'])
def get_ads():
    data = load_data()
    return jsonify(data['ads'])

@app.route('/api/ads', methods=['POST'])
def create_ad():
    data = load_data()
    ad_data = request.json
    
    if not ad_data.get('title') or not ad_data.get('description') or not ad_data.get('price'):
        return jsonify({'error': 'Title, description, and price are required'}), 400
    
    new_ad = {
        'id': len(data['ads']) + 1,
        'title': ad_data['title'],
        'description': ad_data['description'],
        'price': float(ad_data['price']),
        'seller': ad_data.get('seller', 'Anonymous'),
        'created_at': datetime.now().isoformat(),
        'status': 'active'
    }
    
    data['ads'].append(new_ad)
    save_data(data)
    
    return jsonify(new_ad), 201

@app.route('/api/ads/<int:ad_id>', methods=['GET'])
def get_ad(ad_id):
    data = load_data()
    ad = next((a for a in data['ads'] if a['id'] == ad_id), None)
    
    if not ad:
        return jsonify({'error': 'Ad not found'}), 404
    
    return jsonify(ad)

@app.route('/api/ads/<int:ad_id>/offers', methods=['GET'])
def get_offers(ad_id):
    data = load_data()
    offers = [o for o in data['offers'] if o['ad_id'] == ad_id]
    return jsonify(offers)

@app.route('/api/ads/<int:ad_id>/offers', methods=['POST'])
def create_offer(ad_id):
    data = load_data()
    
    # Check if ad exists
    ad = next((a for a in data['ads'] if a['id'] == ad_id), None)
    if not ad:
        return jsonify({'error': 'Ad not found'}), 404
    
    offer_data = request.json
    
    if not offer_data.get('buyer') or not offer_data.get('amount'):
        return jsonify({'error': 'Buyer and amount are required'}), 400
    
    new_offer = {
        'id': len(data['offers']) + 1,
        'ad_id': ad_id,
        'buyer': offer_data['buyer'],
        'amount': float(offer_data['amount']),
        'message': offer_data.get('message', ''),
        'status': 'pending',
        'created_at': datetime.now().isoformat()
    }
    
    data['offers'].append(new_offer)
    save_data(data)
    
    return jsonify(new_offer), 201

@app.route('/api/offers/<int:offer_id>/respond', methods=['POST'])
def respond_to_offer(offer_id):
    data = load_data()
    
    offer = next((o for o in data['offers'] if o['id'] == offer_id), None)
    if not offer:
        return jsonify({'error': 'Offer not found'}), 404
    
    response_data = request.json
    action = response_data.get('action')
    
    if action not in ['accept', 'reject', 'counter']:
        return jsonify({'error': 'Invalid action'}), 400
    
    if action == 'accept':
        offer['status'] = 'accepted'
        # Mark the ad as sold
        ad = next((a for a in data['ads'] if a['id'] == offer['ad_id']), None)
        if ad:
            ad['status'] = 'sold'
    elif action == 'reject':
        offer['status'] = 'rejected'
    elif action == 'counter':
        counter_amount = response_data.get('counter_amount')
        if not counter_amount:
            return jsonify({'error': 'Counter amount required'}), 400
        offer['status'] = 'countered'
        offer['counter_amount'] = float(counter_amount)
        offer['counter_message'] = response_data.get('counter_message', '')
    
    save_data(data)
    return jsonify(offer)

@app.route('/api/users', methods=['POST'])
def create_user():
    data = load_data()
    user_data = request.json
    
    if not user_data.get('username'):
        return jsonify({'error': 'Username is required'}), 400
    
    new_user = {
        'id': len(data['users']) + 1,
        'username': user_data['username'],
        'created_at': datetime.now().isoformat()
    }
    
    data['users'].append(new_user)
    save_data(data)
    
    return jsonify(new_user), 201

if __name__ == '__main__':
    app.run(debug=False, port=5000, host='0.0.0.0')
