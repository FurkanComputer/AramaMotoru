import sys
import webbrowser
import json
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QComboBox
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt

def load_language(lang_code):
    try:
        with open(f"Language_{lang_code}.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

class PlatformLink(QWidget):
    def __init__(self):
        super().__init__()
        self.language = load_language("tr")
        self.initUI()

    def initUI(self):
        self.setWindowTitle("PlatformLink")
        self.setWindowIcon(QIcon("C:/Users/Administrator/Desktop/Projelerim/PlatformLink/search.ico"))
        self.Dark_Theme()
        self.setGeometry(100, 100, 400, 250)
        self.setFixedSize(400, 200)

        main_layout = QVBoxLayout()

        lang_layout = QHBoxLayout()
        self.LanguageBox = QComboBox(self)
        self.LanguageBox.addItem("TR", "tr")
        self.LanguageBox.addItem("EN", "en")
        self.LanguageBox.addItem("DE", "de")
        self.LanguageBox.addItem("AR", "ar")
        self.LanguageBox.setFixedWidth(60)
        self.LanguageBox.currentIndexChanged.connect(self.change_language)
        lang_layout.addStretch()
        lang_layout.addWidget(self.LanguageBox)
        main_layout.addLayout(lang_layout)

        self.Search_input = QLineEdit(self)
        self.Search_input.setPlaceholderText(self.language.get("search_placeholder", "Enter a word to search!"))
        main_layout.addWidget(self.Search_input)

        self.Search_Engine = QComboBox(self)
        engines = ["Google", "Trendyol", "HepsiBurada", "AliExpress", "ÇiçekSepeti",
                   "Dolap", "Youtube", "Udemy", "BTK Akademi", "D&R", "Kitap Yurdu", "Wikipedi", "Cimri"]
        self.Search_Engine.addItems(engines)
        main_layout.addWidget(self.Search_Engine)

        self.Search_Engine_Button = QPushButton(self.language.get("search_button", "Search"), self)
        self.Search_Engine_Button.clicked.connect(self.Search)
        main_layout.addWidget(self.Search_Engine_Button)

        self.Result = QLabel("", self)
        main_layout.addWidget(self.Result)

        self.setLayout(main_layout)

    def Search(self):
        Wordlist_Search = self.Search_input.text()
        if not Wordlist_Search:
            self.Result.setText(self.language.get("result_empty", "Please enter words!"))
            return

        Selected_Engine = self.Search_Engine.currentText()
        url = ""
        if Selected_Engine == "Google":
            url = f"https://www.google.com/search?q={Wordlist_Search}"
        elif Selected_Engine == "Trendyol":
            url = f"https://www.trendyol.com/sr?q={Wordlist_Search}"
        elif Selected_Engine == "HepsiBurada":
            url = f"https://www.hepsiburada.com/ara?q={Wordlist_Search}"
        elif Selected_Engine == "AliExpress":
            url = f"https://www.aliexpress.com/wholesale?SearchText={Wordlist_Search}"
        elif Selected_Engine == "ÇiçekSepeti":
            url = f"https://www.ciceksepeti.com/arama?q={Wordlist_Search}"
        elif Selected_Engine == "Dolap":
            url = f"https://dolap.com/ara?q={Wordlist_Search}"
        elif Selected_Engine == "Youtube":
            url = f"https://www.youtube.com/results?search_query={Wordlist_Search}"
        elif Selected_Engine == "Udemy":
            url = f"https://www.udemy.com/courses/search/?q={Wordlist_Search}"
        elif Selected_Engine == "BTK Akademi":
            url = f"https://www.btkakademi.gov.tr/portal/search?q={Wordlist_Search}"
        elif Selected_Engine == "D&R":
            url = f"https://www.dr.com.tr/Search?q={Wordlist_Search}"
        elif Selected_Engine == "Kitap Yurdu":
            url = f"https://www.kitapyurdu.com/index.php?route=product/search&filter_name={Wordlist_Search}"
        elif Selected_Engine == "Wikipedi":
            url = f"https://tr.wikipedia.org/w/index.php?search={Wordlist_Search}"
        elif Selected_Engine == "Cimri":
            url = f"https://www.cimri.com/arama?q={Wordlist_Search}"
        if url:
            webbrowser.open(url)

    def change_language(self):
        lang_code = self.LanguageBox.currentData()
        self.language = load_language(lang_code)
        self.refresh_ui()

    def refresh_ui(self):
        self.Search_input.setPlaceholderText(self.language.get("search_placeholder", "Enter a word to search!"))
        self.Search_Engine_Button.setText(self.language.get("search_button", "Search"))
        self.Result.setText("")

    def Dark_Theme(self):
        style_sheet = """
        QWidget {
            background-color: #1e1e1e;
            color: #ffffff;
            font-family: "Arial";
            font-size: 14px;
        }
        QPushButton {
            background-color: #444444;
            color: #ffffff;
            border-radius: 10px;
            padding: 10px;
        }
        QPushButton:hover {
            background-color: #555555;
        }
        QPushButton:pressed {
            background-color: #333333;
        }
        QLineEdit, QTextEdit {
            background-color: #333333;
            color: #ffffff;
            border: 1px solid #7E5CAD;
            padding: 5px;
        }
        QLabel {
            color: #ffffff;
            font-size: 16px;
        }
        QComboBox {
            background-color: #333333;
            color: #ffffff;
            border: 1px solid #7E5CAD;
            padding: 5px;
        }
        
        """
        self.setStyleSheet(style_sheet)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = PlatformLink()
    ex.show()
    sys.exit(app.exec_())