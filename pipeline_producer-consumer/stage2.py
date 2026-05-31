import zmq, pickle, os

STAGE1_HOST = os.environ.get('STAGE1_HOST', 'localhost')
PORT_IN     = '5555'
PORT_OUT    = '5556'

context = zmq.Context()

pull = context.socket(zmq.PULL)
pull.connect(f"tcp://{STAGE1_HOST}:{PORT_IN}")

push = context.socket(zmq.PUSH)
push.bind(f"tcp://*:{PORT_OUT}")

print(f"Stage 2 (worker) ready: {STAGE1_HOST}:{PORT_IN} -> :{PORT_OUT}")

while True:
    n      = pickle.loads(pull.recv())
    result = n ** 2                          # nova funcionalidade: eleva ao quadrado
    print(f"[Stage 2] {n}^2 = {result}")
    push.send(pickle.dumps(result))
