async function searchHotels() {
  let loc = document.getElementById('search').value;
  let res = await fetch(`http://localhost:5000/api/hotels?location=${loc}`);
  let hotels = await res.json();
  let html = hotels.map(h => `
    <div class="card">
      <h3>${h.name} - ${h.location}</h3>
      <p>Price: ₹${h.price} / night | Rating: ⭐ ${h.rating}</p>
      <p>ID: ${h.id} | Rooms Available: ${h.rooms}</p>
    </div>`).join('');
  document.getElementById('hotelList').innerHTML = html;
}

async function bookHotel() {
  let data = {
    hotel_id: document.getElementById('hotelId').value,
    customer_name: document.getElementById('custName').value,
    check_in: document.getElementById('checkIn').value,
    check_out: document.getElementById('checkOut').value,
    guests: 2,
    total_price: 2500
  };
  let res = await fetch('http://localhost:5000/api/bookings', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
  let result = await res.json();
  document.getElementById('result').innerText = "Booking Confirmed! ID: " + result.booking.booking_id;
}
window.onload = searchHotels;
