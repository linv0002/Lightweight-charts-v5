import os
import json
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QSizePolicy, QShortcut
from PyQt5.QtGui import QKeySequence
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEnginePage, QWebEngineSettings
from PyQt5.QtWebChannel import QWebChannel
from PyQt5.QtCore import QUrl, QTimer


class ChartWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.view = QWebEngineView()
        self.view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout = QVBoxLayout(self)
        layout.addWidget(self.view)
        self.setLayout(layout)

        html_path = os.path.abspath("chart.html")
        self.view.load(QUrl.fromLocalFile(html_path))
        self._ready = False
        QTimer.singleShot(1000, self.mark_ready)

        # ✅ Enable DevTools
        self.view.settings().setAttribute(QWebEngineSettings.WebAttribute(16), True)

        # ✅ Shortcut to open DevTools
        shortcut = QShortcut(QKeySequence("Ctrl+Shift+I"), self)
        shortcut.activated.connect(self.show_devtools)

        # ✅ Persistent reference to DevTools
        self.devtools_view = None

    def show_devtools(self):
        if self.devtools_view is None:
            self.devtools_view = QWebEngineView()
            devtools_page = QWebEnginePage(self.view.page().profile())
            self.devtools_view.setPage(devtools_page)
            self.view.page().setDevToolsPage(devtools_page)
            self.devtools_view.setWindowTitle("DevTools")
            self.devtools_view.resize(1200, 800)
        self.devtools_view.show()

    def mark_ready(self):
        self._ready = True

    def _run_js(self, script):
        self.view.page().runJavaScript(script)

    def set_candlestick_series(self, series_id, data, options=None):
        if not self._ready:
            QTimer.singleShot(200, lambda: self.set_candlestick_series(series_id, data, options))
            return
        js = f'setCandlestickSeries("{series_id}", {json.dumps(data)}, {json.dumps(options or {})});'
        self._run_js(js)

    def set_line_series(self, series_id, data, options=None, pane_index=0, legend=None):
        if not self._ready:
            QTimer.singleShot(200, lambda: self.set_line_series(series_id, data, options, pane_index, legend))
            return
        legend_js = f'"{legend}"' if legend else 'null'
        js = f'setLineSeries("{series_id}", {json.dumps(data)}, {json.dumps(options or {})}, {pane_index}, {legend_js});'
        self._run_js(js)

    def update_series(self, series_id, bar, historical=False):
        if not self._ready:
            QTimer.singleShot(200, lambda: self.update_series(series_id, bar, historical))
            return
        js = f'updateSeries("{series_id}", {json.dumps(bar)}, {str(historical).lower()});'
        self._run_js(js)

    def create_indicator_pane(self, indicator_id):
        if not self._ready:
            QTimer.singleShot(200, lambda: self.create_indicator_pane(indicator_id))
            return
        js = f'createIndicatorPane("{indicator_id}");'
        self._run_js(js)

    def set_pane_height(self, pane_index, height):
        if not self._ready:
            QTimer.singleShot(200, lambda: self.set_pane_height(pane_index, height))
            return
        js = f'setPaneHeight({pane_index}, {height});'
        self._run_js(js)
