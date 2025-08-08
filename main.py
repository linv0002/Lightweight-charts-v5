import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from chart_widget import ChartWidget

app = QApplication(sys.argv)
chart = ChartWidget()
chart.show()

def load_initial_data():
    candles = [
        {"time": "2024-07-01", "open": 100, "high": 110, "low": 95, "close": 105, "volume": 1200},
        {"time": "2024-07-02", "open": 105, "high": 112, "low": 100, "close": 108, "volume": 900},
        {"time": "2024-07-03", "open": 108, "high": 115, "low": 105, "close": 111, "volume": 1600},
        {"time": "2024-07-04", "open": 111, "high": 113, "low": 104, "close": 106, "volume": 1400},
        {"time": "2024-07-05", "open": 106, "high": 109, "low": 102, "close": 103, "volume": 1100},
    ]
    line = [
        {"time": "2024-07-01", "value": 100},
        {"time": "2024-07-02", "value": 106},
        {"time": "2024-07-03", "value": 110},
        {"time": "2024-07-04", "value": 108},
        {"time": "2024-07-05", "value": 104},
    ]
    rsi = [
        {"time": "2024-07-01", "value": 55},
        {"time": "2024-07-02", "value": 60},
        {"time": "2024-07-03", "value": 58},
        {"time": "2024-07-04", "value": 50},
        {"time": "2024-07-05", "value": 52},
    ]

    chart.set_candlestick_series("candles", candles)
    chart.set_line_series("ma_line", line, {"color": "yellow"}, pane_index=0, legend="ma_line")
    chart.set_line_series("rsi_line", rsi, {"color": "orange"}, pane_index=1, legend="RSI")

    # 🔧 Now that pane 1 exists, we can set the heights
    chart.set_pane_height(1, 0.10)
    chart.set_pane_height(0, 0.90)

    simulate_updates()

def simulate_updates():
    update_data = [
        ("2024-07-06", 103, 108, 100, 106, 1300, 105, 49),
        ("2024-07-07", 106, 110, 104, 109, 1200, 107, 54),
        ("2024-07-08", 109, 112, 107, 111, 1400, 110, 57),
        ("2024-07-09", 111, 115, 108, 114, 1500, 113, 61),
        ("2024-07-10", 114, 117, 110, 116, 1250, 115, 63),
    ]
    for i, (time, open_, high, low, close, vol, ma, rsi_val) in enumerate(update_data):
        def make_update(t=time, o=open_, h=high, l=low, c=close, v=vol, ma_=ma, rsi_=rsi_val):
            chart.update_series("candles", {
                "time": t, "open": o, "high": h, "low": l, "close": c, "volume": v
            })
            chart.update_series("ma_line", {"time": t, "value": ma_})
            chart.update_series("rsi_line", {"time": t, "value": rsi_})
        QTimer.singleShot((i + 1) * 5000, make_update)

QTimer.singleShot(1500, load_initial_data)
sys.exit(app.exec_())
