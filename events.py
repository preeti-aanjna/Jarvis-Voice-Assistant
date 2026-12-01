"""Voice thread aur GUI ke beech ka 'dakiya' (message queue).

Tkinter thread-safe nahi hai: window ko sirf main thread chhoo sakta hai.
Isliye voice thread seedha GUI nahi badalta, bas yahan message daalta hai,
aur GUI har 50ms mein queue check karke khud update hota hai.
"""
import queue

messages = queue.Queue()
current_state = "waiting"   # waiting / listening / thinking / speaking


def emit(kind, data):
    """kind: 'state', 'user' ya 'jarvis'."""
    messages.put((kind, data))


def set_state(state):
    global current_state
    current_state = state
    emit("state", state)