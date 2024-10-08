import ctypes
import os

client = ctypes.WinDLL(os.path.join("..", "server", "build", "Game.dll"))

reset_func = ctypes.WINFUNCTYPE(ctypes.c_void_p)(("Reset", client),)

reset_func()
