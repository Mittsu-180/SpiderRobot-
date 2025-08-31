import sys
import platform
import serial
from PySide6.QtWidgets import QApplication, QMainWindow, QDialog, QWidget, QVBoxLayout
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QPainter, QPen, QColor
from ui_SpiderConApp import Ui_MainWindow
from ui_CommandWindow import Ui_Dialog
import serial.tools.list_ports 
import math


class RadarWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(600, 300)
        self.points = []  # (angle, distance)
        self.angle_start = -90
        self.angle_end = 90
        self.current_angle = 0
        self.scale = 10  # 1cmを10ピクセルとして描画


    def update_data(self, angle, distance):
        self.points.append((angle, distance))
        if len(self.points) > 100:
            self.points.pop(0)
        self.current_angle = angle
        self.update()


    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(0, 0, 0))
        try:
            painter.setRenderHint(QPainter.Antialiasing)
            w, h = self.width(), self.height()
            cx, cy = w // 2 -15, h 
            max_r = min(cx, cy) 

            # 背景グリッド
            painter.setPen(QPen(Qt.darkGreen, 1, Qt.DashLine))
            for r in range(50, max_r, 50):
                painter.drawEllipse(cx - r, cy - r, r * 2, r * 2)
            for ang in range(self.angle_start, self.angle_end + 1, 10):
                rad = math.radians(ang)
                x = cx + max_r * math.cos(rad - math.pi / 2)
                y = cy + max_r * math.sin(rad - math.pi / 2)
                painter.drawLine(cx, cy, int(x), int(y))

            # 点群（フェード付き）
            for idx, (angle, dist) in enumerate(self.points):
                alpha = max(0, 255 - idx * (255 // len(self.points)))
                painter.setPen(QPen(QColor(255, 0, 0, alpha), 4))
                rad = - math.radians(angle - 90)
                r = dist * self.scale
                x = cx + r * math.cos(rad - math.pi / 2)
                y = cy + r * math.sin(rad - math.pi / 2)
                painter.drawPoint(int(x), int(y))

            # スキャンライン
            painter.setPen(QPen(Qt.green, 2))
            ang = self.current_angle
            rad = - math.radians(ang - 90)
            x = cx + max_r * math.cos(rad - math.pi / 2)
            y = cy + max_r * math.sin(rad - math.pi / 2)
            painter.drawLine(cx, cy, int(x), int(y))
        finally:
            painter.end()


class RobotController(QMainWindow):
    def __init__(self, port=None,baudrate=9600):
        super().__init__()
        self.setWindowTitle("SpiderControllar")
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.serial = None 

        #OSに応じてポートを自動選択
        self.port = port or self.detect_port()
        self.baudrate = baudrate
        
        
        if self.port:
            try:
                self.serial = serial.Serial(self.port, self.baudrate, timeout=1)
                print(f"接続しました: {self.port}")
            except serial.SerialException as e:
                print(f"シリアルポート接続エラー: {e}")
        else:
            print("Arduinoポートが見つかりませんでした。")


        # コマンド送信用タイマー
        self.command_timer = QTimer()
        self.command_timer.setInterval(100) # 100msごとに送信
        self.command_timer.timeout.connect(self.send_repeated_command)
        self.current_command = None

        # メニューからCommandWindowを開く
        self.command_window = QDialog()
        self.command_ui = Ui_Dialog()
        self.command_ui.setupUi(self.command_window)
        self.ui.actionOpen_Commnd_Window.triggered.connect(self.command_window.show)


        self.command_timer = QTimer()
        self.command_timer.setInterval(100)  # 100msごとに送信
        self.command_timer.timeout.connect(self.send_repeated_command)


        # レーダー表示
        self.radar = RadarWidget()
        layout = QVBoxLayout()
        layout.addWidget(self.radar)
        self.ui.RadarWindow.setLayout(layout)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.read_serial)
        self.timer.start(50)


        self.init_ui()


    def detect_port(self):
        ports = serial.tools.list_ports.comports()
        system = platform.system()

        for port in ports:
            if system == "Windows":
                # Windowsなら COMポート、Arduino の記述があるものを探す
                if "Arduino" in port.description or "CH340" in port.description:
                    return port.device
            elif system == "Darwin":
                # macOS (Darwin) の場合は /dev/tty.usbmodem や CH340 を探す
                if "usbmodem" in port.device or "usbserial" in port.device or "CH340" in port.description:
                    return port.device
            elif system == "Linux":
                # Linux対応 (必要なら)
                if "ttyUSB" in port.device or "ttyACM" in port.device:
                    return port.device

        return None


    def init_ui(self):
        
        #前進
        self.ui.forward_button_2.setAutoRepeat(False) #物理的に押している間の自動リピートではなく自作制御
        self.ui.forward_button_2.pressed.connect(lambda: self.start_sending('F'))
        self.ui.forward_button_2.released.connect(self.stop_sending)
        #後退
        self.ui.back_button.setAutoRepeat(False)
        self.ui.back_button.pressed.connect(lambda: self.start_sending('B'))
        self.ui.back_button.released.connect(self.stop_sending)
        #左へ
        self.ui.left_button.setAutoRepeat(False)
        self.ui.left_button.pressed.connect(lambda: self.start_sending('L'))
        self.ui.left_button.released.connect(self.stop_sending)
        #右へ
        self.ui.right_button.setAutoRepeat(False)
        self.ui.right_button.pressed.connect(lambda: self.start_sending('R'))
        self.ui.right_button.released.connect(self.stop_sending)
        #首左
        self.ui.neck_L_button.setAutoRepeat(False)
        self.ui.neck_L_button.pressed.connect(lambda: self.start_neck_move(+1))
        self.ui.neck_L_button.released.connect(self.nk_stop_sending)
        self.current_neck_angle = 90  # 初期角度（中央）
        #首右
        self.ui.neck_R_button.setAutoRepeat(False)
        self.ui.neck_R_button.pressed.connect(lambda: self.start_neck_move(-1))
        self.ui.neck_R_button.released.connect(self.nk_stop_sending)

        #別ウィンドウアクションコマンド
        #スタンドポジション
        self.command_ui.sdhome_button.clicked.connect(lambda: self.start_sending('A'))
        #座る
        self.command_ui.sithome_button.clicked.connect(lambda: self.start_sending('C'))
        #アップダウン
        self.command_ui.downaction_Button.clicked.connect(lambda: self.start_sending('D'))
        #手を振る
        self.command_ui.wink_button.clicked.connect(lambda: self.start_sending('E'))
        #スタンド1
        self.command_ui.std1_button.clicked.connect(lambda: self.start_sending('G'))
        #スタンド2
        self.command_ui.std2_button.clicked.connect(lambda: self.start_sending('H'))
        #スタンド3
        self.command_ui.std3_button.clicked.connect(lambda: self.start_sending('I'))
        #ツイスト
        self.command_ui.twist_button.clicked.connect(lambda: self.start_sending('J'))


    # ウィンドウを閉じるとシリアルポートを安全に閉じる
    def closeEvent(self, event):
        if self.serial and self.serial.is_open:
            self.serial.close()
        event.accept()


    def start_sending(self, command):
        self.current_command = command
        self.command_timer.start()
        print(f"Start sending: {command}")


    def stop_sending(self):
        self.command_timer.stop()
        self.serial.write(b'S\n')  
        print("Stop sending")


    def send_repeated_command(self):
        if self.current_command and self.serial and self.serial.is_open:
            self.serial.write((self.current_command + '\n').encode())


    def read_serial(self):
        if self.serial is None or not self.serial.is_open:
            return
        if self.serial.in_waiting:
            try:
                line = self.serial.readline().decode().strip()
                if "A:" in line and "D:" in line:
                    angle = int(line.split(",")[0].split(":")[1])
                    distance = int(line.split(",")[1].split(":")[1])
                    self.radar.update_data(angle, distance)
            except Exception as e:
                print(f"Error: {e}")


    #首角度を指定して送信
    def send_angle_command(self, angle):
        if self.serial and self.serial.is_open:
            cmd = f'ANGLE:{angle}\n'
            self.serial.write((cmd + '\n').encode())
            print(f"Sent angle command: {cmd.strip()}")


    #ネック、レーダー操作関数
    def start_neck_move(self, direction):
        # direction: +1（左）または -1（右）
        self.neck_timer = QTimer(self)
        self.neck_timer.timeout.connect(lambda: self._move_neck(direction))
        self.neck_timer.start(100)


    def _move_neck(self, direction):
        new_angle = self.current_neck_angle + direction * 5

        # 左（+1）の場合は最大150まで、右（-1）の場合は最小30まで
        if 30 <= new_angle <= 150:
            self.current_neck_angle = new_angle
            self.send_angle_command(self.current_neck_angle)
            print(f"Neck angle: {self.current_neck_angle}")
        else:
            self.neck_timer.stop()



    def nk_stop_sending(self):
        if hasattr(self, 'neck_timer') and self.neck_timer.isActive():
            self.neck_timer.stop()
        print("Stop sending")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RobotController()
    window.show()
    sys.exit(app.exec())