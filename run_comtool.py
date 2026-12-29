import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
if sys.path[0] != ROOT:
    sys.path.insert(0, ROOT)

from COMTool.main2 import main
from COMTool.parameters import log


def restart_program():
    python = sys.executable
    log.i("Restarting program, comand: {} {}".format(python, *sys.argv))
    os.execl(python, python, *sys.argv)


if __name__ == "__main__":
    while True:
        ret = main()
        if ret is not None:
            break
        restart_program()
    sys.exit(ret)
