import zmq, pickle, os

STAGE2_HOST = os.environ.get('STAGE2_HOST', 'localhost')
PORT_IN     = '5556'

context = zmq.Context()
pull    = context.socket(zmq.PULL)
pull.connect(f"tcp://{STAGE2_HOST}:{PORT_IN}")

print(f"Stage 3 (consumer) ready: pulling from {STAGE2_HOST}:{PORT_IN}")
total = 0

while True:
    result  = pickle.loads(pull.recv())
    total  += result
    print(f"[Stage 3] received {result}, running total: {total}")
