import matplotlib.pyplot as plt
import numpy as np

# 1. Mehrere Subplots erstellen (hier 2x2)
fig, axes = plt.subplots(2, 2, figsize=(8, 6))
x = np.linspace(0, 10, 100)

for i, ax in enumerate(axes.flat):
    ax.plot(x, np.sin(x + i))
    ax.set_title(f"Diagramm {i + 1}")

# Variablen für das Debouncing
debounce_timer = None
last_zoomed_ax = None
first = None

def execute_zoom_action(ax):
    """Diese Funktion wird nach dem Zoomen garantiert nur EINMAL aufgerufen."""
    global first
    if first is None:
        first = 1
    else:
        x_min, x_max = ax.get_xlim()
        y_min, y_max = ax.get_ylim()
        print(f"[{ax.get_title()}] Zoom abgeschlossen -> X: ({x_min:.2f}, {x_max:.2f}), Y: ({y_min:.2f}, {y_max:.2f})")

        #for i, ax in enumerate(axes.flat):
        #    ax.set(xlim=(x_min, x_max), ylim=(y_min, y_max))



def on_lim_changed(event_ax):
    """Callback für xlim_changed und ylim_changed (feuert doppelt)."""
    global debounce_timer, last_zoomed_ax
    last_zoomed_ax = event_ax

    # Falls bereits ein Timer läuft, diesen stoppen (zurücksetzen)
    if debounce_timer is not None:
        debounce_timer.stop()

    # Neuen Timer mit 10 ms Verzögerung starten
    debounce_timer = fig.canvas.new_timer(interval=10)
    debounce_timer.single_shot = True  # Timer soll nur einmalig auslösen
    debounce_timer.add_callback(execute_zoom_action, last_zoomed_ax)
    debounce_timer.start()


def on_zoom(event_ax):
    x_min, x_max = event_ax.get_xlim()
    y_min, y_max = event_ax.get_ylim()
    print(f"[{event_ax.get_title()}] Zoom erkannt! Neue Grenzen -> X: ({x_min:.2f}, {x_max:.2f}), Y: ({y_min:.2f}, {y_max:.2f})")

# 2. Alle Subplots in einer Schleife verbinden
for ax in axes.flat:
    ax.callbacks.connect('xlim_changed', on_zoom)
    ax.callbacks.connect('ylim_changed', on_zoom)

plt.tight_layout()
plt.show()
