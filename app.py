from flask import Flask, jsonify, request
from flask_cors import CORS
import datetime

app = Flask(__name__)
CORS(app)

# Sample Hotels Data
hotels = [
  {"id": 1, "name": "Hotel Paradise", "location": "Hyderabad", "price": 2500, "rating": 4.5, "rooms": 10, "image": "hotel1.jpg", "amenities": ["WiFi", "Pool", "Breakfast"]},
  {"id": 2, "name": "City Grand", "location": "Vijayawada", "price": 1800, "rating": 4.2, "rooms": 15, "image": "hotel2.jpg", "amenities": ["WiFi", "Parking"]},
  {"id": 3, "name": "Royal Stay", "location": "Vizag", "price": 3200, "rating": 4.8, "rooms": 8, "image": "hotel3.jpg", "amenities": ["WiFi", "Pool", "Spa", "Breakfast"]}
]

bookings = []

# API 1: Get All Hotels
@app.route('/api/hotels', methods=['GET'])
def get_hotels():
    location = request.args.get('location')
    if location:
        result = [h for h in hotels if location.lower() in h['location'].lower()]
        return jsonify(result)
    return jsonify(hotels)

# API 2: Get Hotel by ID
@app.route('/api/hotels/<int:hotel_id>', methods=['GET'])
def get_hotel(hotel_id):
    hotel = next((h for h in hotels if h['id'] == hotel_id), None)
    if hotel:
        return jsonify(hotel)
    return jsonify({"error": "Hotel not found"}), 404

# API 3: Create Booking
@app.route('/api/bookings', methods=['POST'])
def create_booking():
    data = request.json
    booking = {
        "booking_id": len(bookings) + 1001,
        "hotel_id": data.get('hotel_id'),
        "customer_name": data.get('customer_name'),
        "check_in": data.get('check_in'),
        "check_out": data.get('check_out'),
        "guests": data.get('guests'),
        "total_price": data.get('total_price'),
        "status": "Confirmed",
        "created_at": str(datetime.datetime.now())
    }
    bookings.append(booking)
    return jsonify({"message": "Booking Successful", "booking": booking}), 201

# API 4: Get All Bookings
@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    return jsonify(bookings)

# API 5: Cancel Booking
@app.route('/api/bookings/<int:booking_id>', methods=['DELETE'])
def cancel_booking(booking_id):
    global bookings
    bookings = [b for b in bookings if b['booking_id'] != booking_id]
    return jsonify({"message": "Booking Cancelled"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
