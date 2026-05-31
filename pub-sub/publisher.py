import zmq, time, random, os

PORT = os.environ.get('PORT', '5555')

context = zmq.Context()
socket  = context.socket(zmq.PUB)
socket.bind(f"tcp://*:{PORT}")
print(f"Publisher ready on port {PORT}")

while True:
    time.sleep(2)
    socket.send_string(f"TIME {time.asctime()}")
    temp = round(random.uniform(20.0, 35.0), 1)
    socket.send_string(f"TEMP {temp} C")   # nova funcionalidade: topico de temperatura
