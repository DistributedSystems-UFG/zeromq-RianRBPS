import zmq, os, sys

PUB_HOST = os.environ.get('PUB_HOST', 'localhost')
PORT     = os.environ.get('PORT', '5555')
topic    = sys.argv[1] if len(sys.argv) > 1 else 'TIME'  # TIME ou TEMP

context = zmq.Context()
socket  = context.socket(zmq.SUB)
socket.connect(f"tcp://{PUB_HOST}:{PORT}")
socket.setsockopt_string(zmq.SUBSCRIBE, topic)
print(f"Subscribed to '{topic}' from {PUB_HOST}:{PORT}")

for _ in range(10):
    print(socket.recv_string())
