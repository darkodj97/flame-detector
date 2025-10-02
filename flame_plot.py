import time
from collections import deque
import matplotlib.pyplot as plt
import serial

# Port and baud
PORT = "COM3"
BAUD = 9600

EMIT_INTERVAL = 0.5  
WINDOW_SECONDS = 60  
YMIN, YMAX = 0, 1023

# Serial port
ser = serial.Serial(PORT, BAUD, timeout=0.05)  # Short timeout
time.sleep(2.0)  # Wait for arduino

# Buffer
maxlen = int(WINDOW_SECONDS / EMIT_INTERVAL)
values_avg = deque([0] * maxlen, maxlen=maxlen)
times = deque(range(-maxlen + 1, 1), maxlen=maxlen)
samples = []

plt.ion()
fig, ax = plt.subplots()
(line,) = ax.plot(times, values_avg, lw=2)
ax.set_title("Flame sensor")
ax.set_xlabel("time")
ax.set_ylabel("intensity (0–1023)")
ax.set_ylim(YMIN, YMAX)
ax.set_xlim(times[0], times[-1])
ax.grid(True)
fig.canvas.manager.set_window_title("Flame Detector")

last_emit = time.monotonic()

def read_available():
    """Fetch all pending serial lines."""
    now = time.monotonic()
    got_any = False
    while ser.in_waiting:
        raw = ser.readline()
        if not raw:
            break
        try:
            val = int(raw.decode("utf-8", errors="ignore").strip())
        except ValueError:
            continue
        samples.append((now, val))
        got_any = True
    return got_any

try:
    while True:
        read_available()

        now = time.monotonic()
        if (now - last_emit) >= EMIT_INTERVAL:
            window_samples = [v for (t, v) in samples if t > last_emit]

            if window_samples:
                avg_val = sum(window_samples) / len(window_samples)
            else:
                avg_val = values_avg[-1] if values_avg else 0

            # Refresh graph
            values_avg.append(avg_val)
            times.append(times[-1] + 1)
            line.set_data(times, values_avg)
            ax.set_xlim(times[0], times[-1])

            plt.draw()
            plt.pause(0.001)

            # Clear old samples
            samples = [pair for pair in samples if pair[0] > last_emit]
            last_emit = now

        time.sleep(0.01)

except KeyboardInterrupt:
    pass
finally:
    try:
        ser.close()
    except Exception:
        pass

plt.ioff()
plt.show()
