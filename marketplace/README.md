# Simple Marketplace Website

A simple marketplace website where users can create ads with descriptions and prices, and other users can make offers and negotiate prices.

## Features

- **Create Ads**: Users can post items for sale with title, description, and price
- **Browse Ads**: View all available listings
- **Make Offers**: Buyers can submit price offers on items
- **Negotiate**: Sellers can accept, reject, or counter offers
- **Track Status**: Monitor ad status (active/sold) and offer status

## Project Structure

```
marketplace/
├── backend/
│   └── app.py          # Flask backend API
└── frontend/
    └── index.html      # Single-page HTML frontend
```

## Setup & Running

### 1. Install Dependencies

```bash
pip install flask flask-cors
```

### 2. Start the Backend

```bash
cd marketplace/backend
python app.py
```

The backend will start on `http://localhost:5000`

### 3. Open the Frontend

Open `marketplace/frontend/index.html` in your web browser, or serve it with a simple HTTP server:

```bash
cd marketplace/frontend
python -m http.server 8080
```

Then visit `http://localhost:8080`

## API Endpoints

- `GET /api/ads` - Get all ads
- `POST /api/ads` - Create a new ad
- `GET /api/ads/<id>` - Get a specific ad
- `GET /api/ads/<id>/offers` - Get offers for an ad
- `POST /api/ads/<id>/offers` - Submit an offer
- `POST /api/offers/<id>/respond` - Respond to an offer (accept/reject/counter)
- `POST /api/users` - Create a user

## Data Storage

Data is stored in a JSON file (`backend/data.json`) for simplicity. The file is created automatically when the backend starts.

## Usage Flow

1. **Seller**: Create an ad with item details and price
2. **Buyer**: Browse ads and click "Make Offer" on items of interest
3. **Buyer**: Submit an offer amount (can be different from asking price)
4. **Seller**: View offers and choose to:
   - **Accept**: Mark the item as sold
   - **Reject**: Decline the offer
   - **Counter**: Propose a different price
5. **Negotiation**: Continue until both parties agree or walk away
