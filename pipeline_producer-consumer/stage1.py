import zmq, time, random, pickle

PORT_OUT = '5555'

context = zmq.Context()
push    = context.socket(zmq.PUSH)
push.bind(f"tcp://*:{PORT_OUT}")
print(f"Stage 1 (producer) ready on port {PORT_OUT}")

while True:
    n = random.randint(1, 20)
    print(f"[Stage 1] produced: {n}")
    push.send(pickle.dumps(n))
    time.sleep(1)
