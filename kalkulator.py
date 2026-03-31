#Nama : Wiwik Putri
#NIM : F1D02310096
#Kelas : TI-C

import sys
# Import komponen PyQt5 buat bikin tampilan
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QComboBox,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt

# Class utama aplikasi
class Kalkulator(QWidget):
    def __init__(self):
        super().__init__()

        # Set judul + ukuran biar gak kepanjangan
        self.setWindowTitle("Kalkulator")
        self.setFixedWidth(300)

        # ===== Label =====
        # Buat kasih tau ini input apa
        self.lbl1 = QLabel("Angka Pertama")
        self.lbl_op = QLabel("Operasi")
        self.lbl2 = QLabel("Angka Kedua")

        # ===== Input =====
        # Tempat user masukin angka
        self.input1 = QLineEdit()
        self.input2 = QLineEdit()

        # ===== Error Label =====
        # Buat nampilin error kalau input salah
        self.error1 = QLabel("")
        self.error1.setStyleSheet("color: red; font-size: 10px;")

        self.error2 = QLabel("")
        self.error2.setStyleSheet("color: red; font-size: 10px;")

        # ===== Combo =====
        # Dropdown buat pilih operasi (+, -, dll)
        self.combo = QComboBox()
        self.combo.addItems(["+ Tambah", "- Kurang", "x Kali", "÷ Bagi"])

        # ===== Button =====
        # Tombol hitung (awal-awal dimatiin dulu)
        self.btn_hitung = QPushButton("Hitung (Enter)")
        self.btn_hitung.setEnabled(False)

        # Tombol buat reset
        self.btn_clear = QPushButton("Clear (Esc)")
        self.btn_clear.setStyleSheet("background-color: red; color: white;")

        # ===== Hasil =====
        # Tempat nampilin hasil perhitungan
        self.label_hasil = QLabel("Hasil: —")
        self.label_hasil.setStyleSheet("background: #eee; padding: 10px;")

        # Info kecil kalau input belum valid
        self.info = QLabel("⚠ Input tidak valid — tombol Hitung dinonaktifkan")
        self.info.setStyleSheet("color: red; font-size: 10px;")

        # ===== Layout utama =====
        # Susun ke bawah
        layout = QVBoxLayout()

        layout.addWidget(self.lbl1)
        layout.addWidget(self.input1)
        layout.addWidget(self.error1)

        layout.addWidget(self.lbl_op)
        layout.addWidget(self.combo)

        layout.addWidget(self.lbl2)
        layout.addWidget(self.input2)
        layout.addWidget(self.error2)

        # Tombol dibikin sebelahan biar lebih rapi
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_hitung)
        btn_layout.addWidget(self.btn_clear)

        layout.addLayout(btn_layout)

        layout.addWidget(self.label_hasil)
        layout.addWidget(self.info)

        # Pasang layout ke window
        self.setLayout(layout)

        # ===== Event =====
        # Setiap user ngetik langsung dicek
        self.input1.textChanged.connect(self.validasi)
        self.input2.textChanged.connect(self.validasi)

        # Klik tombol
        self.btn_hitung.clicked.connect(self.hitung)
        self.btn_clear.clicked.connect(self.clear)

    # Cek ini angka atau bukan
    def is_number(self, text):
        try:
            float(text)
            return True
        except:
            return False

    # Validasi input (jalan terus tiap ngetik)
    def validasi(self):
        valid1 = self.is_number(self.input1.text())
        valid2 = self.is_number(self.input2.text())

        # Kalau salah → kasih tanda merah + pesan
        if not valid1 and self.input1.text():
            self.input1.setStyleSheet("border: 2px solid red;")
            self.error1.setText("⚠ Input harus berupa angka")
        else:
            self.input1.setStyleSheet("")
            self.error1.setText("")

        if not valid2 and self.input2.text():
            self.input2.setStyleSheet("border: 2px solid red;")
            self.error2.setText("⚠ Input harus berupa angka")
        else:
            self.input2.setStyleSheet("")
            self.error2.setText("")

        # Tombol aktif kalau dua-duanya valid
        self.btn_hitung.setEnabled(valid1 and valid2)

    # Fungsi buat hitung
    def hitung(self):
        a = float(self.input1.text())
        b = float(self.input2.text())
        op = self.combo.currentText()

        # Cek operasi
        if "+" in op:
            hasil = a + b
        elif "-" in op:
            hasil = a - b
        elif "×" in op:
            hasil = a * b
        elif "÷" in op:
            if b == 0:
                self.label_hasil.setText("Gak bisa bagi 0")
                return
            hasil = a / b

        # Tampilkan hasilnya
        self.label_hasil.setText(f"Hasil: {hasil}")

    # Reset semua
    def clear(self):
        self.input1.clear()
        self.input2.clear()
        self.label_hasil.setText("Hasil: —")
        self.btn_hitung.setEnabled(False)

    def keyPressEvent(self, event):
        # Enter → hitung
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            if self.btn_hitung.isEnabled():
                self.hitung()
        # Esc → clear
        elif event.key() == Qt.Key_Escape:
            self.clear()

    # Konfirmasi pas mau keluar
    def closeEvent(self, event):
        reply = QMessageBox.question(
            self, "Konfirmasi",
            "Yakin ingin keluar?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


# Program utama
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Kalkulator()
    window.show()
    sys.exit(app.exec_())