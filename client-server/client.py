import zmq, os, sys

SERVER = os.environ.get('SERVER_HOST', 'localhost')
PORT   = os.environ.get('PORT', '5555')

context = zmq.Context()
socket  = context.socket(zmq.REQ)
socket.connect(f"tcp://{SERVER}:{PORT}")

msgs = sys.argv[1:] if len(sys.argv) > 1 else ['Hello World', 'Sistemas Distribuidos', 'ZeroMQ']

for msg in msgs:
    socket.send_string(msg)
    reply = socket.recv_string()
    print(f"{msg!r}  ->  {reply!r}")

socket.send_string('STOP')
socket.recv_string()
