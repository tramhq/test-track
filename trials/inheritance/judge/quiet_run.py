"""Run the quiet run (trials/quiet/measure.py) as it is, on the trial's ports.

    $BROWSER_PYTHON quiet_run.py <first port> <last port> --app <tree> [measure.py's other options]

measure.py starts each server process on 127.0.0.1:0 and its one TCP hop on
port 0, so the system picks the ports. This machine's rules give the trial
ports 5900 to 5999. Here each of those port-0 requests gets the next free port
from the range given, and nothing else in measure.py changes. Run it with the
repository's root as the working folder, as measure.py's own help says.
"""

import socket
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

import trials.quiet.measure as measure  # noqa: E402

first, last = int(sys.argv[1]), int(sys.argv[2])
cursor = [first]
create_server = socket.create_server


def next_port():
    for _ in range(last - first + 1):
        port = cursor[0]
        cursor[0] = first if port >= last else port + 1
        try:
            with create_server(("127.0.0.1", port)):
                return port
        except OSError:
            continue
    raise RuntimeError(f"no free port from {first} to {last}")


def server(binary, database, address="127.0.0.1:0", **settings):
    if address.endswith(":0"):
        address = f"127.0.0.1:{next_port()}"
    return original_server(binary, database, address, **settings)


def placed_create_server(address, *arguments, **options):
    if address[1] == 0:
        address = (address[0], next_port())
    return create_server(address, *arguments, **options)


original_server = measure.server
measure.server = server
socket.create_server = placed_create_server
sys.argv = ["trials.quiet.measure", *sys.argv[3:]]
raise SystemExit(measure.main())
