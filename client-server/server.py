import zmq, os

PORT = os.environ.get('PORT', '5555')

context = zmq.Context()
socket  = context.socket(zmq.REP)
socket.bind(f"tcp://*:{PORT}")
print(f"Server ready on port {PORT}")

while True:
    msg = socket.recv_string()
    if msg == 'STOP':
        socket.send_string('OK')
        break
    reply = msg.upper()[::-1]   # nova funcionalidade: maiusculas + invertido
    print(f"Request: {msg!r}  ->  Reply: {reply!r}")
    socket.send_string(reply)
