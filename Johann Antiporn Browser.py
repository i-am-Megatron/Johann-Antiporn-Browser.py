import sys
import dns.resolver 
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWebEngineWidgets import *
BLOCKED_SITES = ('onlyfans.com','pornhub.com','xvideos.com','xhamster.com','trikepatrol.com','tiava.com','thepornguy.org','katorsex.com',
                 'lootedpinay.com',)
import os 
import urllib.request
LIST_URL = "https://raw.githubusercontent.com/StevenBlack/hosts/master/alternates/porn-only/hosts"
if getattr(sys, "frozen", False):
    APP_FOLDER = os.path.dirname(os.path.abspath(__file__))
LIST_FILE = os.path.join(APP_FOLDER, "porn_sites.ext")

def load_blocked_sites():
    try:
        with urllib.request.urlopen(LIST_URL, timeout=120) as response:
            data = response.read()
        with open(LIST_FILE, "wb") as f:
            f.write(data)
    except OSError as error:
        print("Could not update the list:", error)

    sites = set(BLOCKED_SITES)
    if os.path.exists(LIST_FILE):
        with open(LIST_FILE, encoding="utf-8") as f:
            for line in f:
                parts = line.split()
                if len(parts) >= 2 and parts[0] == "0.0.0.0":
                    sites.add(parts[1].lower())
    print("Blocked sites loaded:", len(sites))
    return sites

ALL_BLOCKED_SITES = load_blocked_sites()

ALL_BLOCKED_SITES = load_blocked_sites()

    


BLOCKED_WORDS = ("porn", "xxx", "xnxx", "xvideos", "xhamster","hentai")

class FilteredPage(QWebEnginePage):
    def acceptNavigationRequest(self, url, type, isMainFrame):
        address =QUrl.fromPercentEncoding(bytes(url.toEncoded())).lower()
        host = url.host().lower()
        parts = host.split(".")
        site_blocked = any(".".join(parts[i:]) in ALL_BLOCKED_SITES for i in range(len(parts)))
                      
        word_blocked = any(word in address for word in BLOCKED_WORDS)

        if site_blocked or word_blocked:
            if isMainFrame:
                QMessageBox.warning(self.view(), "Blocked", "This Site Is Prohibited.")
            return False
        return super().acceptNavigationRequest(url, type, isMainFrame)




class AntiPorn(QMainWindow):

    def __init__(self, *args, **kwargs):
        super(AntiPorn, self).__init__(*args, **kwargs)

        self.window = QWidget()
        self.window.setWindowTitle("Antiporn Web Browser")

        self.layout = QVBoxLayout()
        self.horizontal = QHBoxLayout()

        self.url_bar = QTextEdit()
        self.url_bar.setMaximumHeight(30)

        self.go_btn = QPushButton("Go")
        self.go_btn.setMinimumHeight(30)

        self.back_btn = QPushButton(">")
        self.back_btn.setMinimumHeight(30)

        self.forward_btn = QPushButton("<")
        self.forward_btn.setMinimumHeight(30)

        self.horizontal.addWidget(self.url_bar)
        self.horizontal.addWidget(self.go_btn)
        self.horizontal.addWidget(self.back_btn)
        self.horizontal.addWidget(self.forward_btn)

        self.browser = QWebEngineView()
        self.browser.setPage(FilteredPage(self.browser))

        self.layout.addLayout(self.horizontal)
        self.layout.addWidget(self.browser)


        self.browser.setUrl(QUrl("http://google.com"))

        self.window.setLayout(self.layout)
        self.window.show()
app = QApplication(sys.argv)
window = AntiPorn()
app.exec_()  