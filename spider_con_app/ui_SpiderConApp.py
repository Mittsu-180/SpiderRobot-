# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SpiderConApp.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QLayout, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setWindowModality(Qt.WindowModality.NonModal)
        MainWindow.setEnabled(True)
        MainWindow.resize(1161, 693)
        self.actionOpen_Commnd_Window = QAction(MainWindow)
        self.actionOpen_Commnd_Window.setObjectName(u"actionOpen_Commnd_Window")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_2 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setSizeConstraint(QLayout.SizeConstraint.SetMinAndMaxSize)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setMaximumSize(QSize(100, 50))
        font = QFont()
        font.setFamilies([u"Hiragino Maru Gothic ProN"])
        font.setPointSize(20)
        font.setBold(False)
        font.setItalic(False)
        self.label.setFont(font)
        self.label.setFrameShape(QFrame.Shape.NoFrame)
        self.label.setFrameShadow(QFrame.Shadow.Plain)
        self.label.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_2.addWidget(self.label)

        self.RadarWindow = QFrame(self.centralwidget)
        self.RadarWindow.setObjectName(u"RadarWindow")
        self.RadarWindow.setMinimumSize(QSize(600, 300))
        self.RadarWindow.setMaximumSize(QSize(1000000, 1000000))
        self.RadarWindow.setFrameShape(QFrame.Shape.StyledPanel)
        self.RadarWindow.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_2.addWidget(self.RadarWindow)


        self.horizontalLayout_2.addLayout(self.verticalLayout_2)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, -1, 0, -1)
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(0, 0))
        self.label_2.setMaximumSize(QSize(16777215, 50))
        self.label_2.setFont(font)
        self.label_2.setFrameShape(QFrame.Shape.NoFrame)
        self.label_2.setFrameShadow(QFrame.Shadow.Plain)
        self.label_2.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout.addWidget(self.label_2)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, 0, 0, 0)
        self.neck_L_button = QPushButton(self.centralwidget)
        self.neck_L_button.setObjectName(u"neck_L_button")
        self.neck_L_button.setMaximumSize(QSize(100, 30))
        font1 = QFont()
        font1.setFamilies([u"Hiragino Maru Gothic ProN"])
        self.neck_L_button.setFont(font1)

        self.horizontalLayout.addWidget(self.neck_L_button)

        self.neck_R_button = QPushButton(self.centralwidget)
        self.neck_R_button.setObjectName(u"neck_R_button")
        self.neck_R_button.setMaximumSize(QSize(100, 30))
        self.neck_R_button.setFont(font1)

        self.horizontalLayout.addWidget(self.neck_R_button)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(1000, 50))
        self.label_4.setFont(font)
        self.label_4.setFrameShape(QFrame.Shape.NoFrame)
        self.label_4.setFrameShadow(QFrame.Shadow.Plain)
        self.label_4.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout.addWidget(self.label_4)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(-1, 25, 0, 49)
        self.forward_button_2 = QPushButton(self.centralwidget)
        self.forward_button_2.setObjectName(u"forward_button_2")
        self.forward_button_2.setFont(font1)
        self.forward_button_2.setAutoDefault(False)

        self.gridLayout.addWidget(self.forward_button_2, 0, 1, 1, 1)

        self.left_button = QPushButton(self.centralwidget)
        self.left_button.setObjectName(u"left_button")
        self.left_button.setFont(font1)

        self.gridLayout.addWidget(self.left_button, 1, 0, 1, 1)

        self.right_button = QPushButton(self.centralwidget)
        self.right_button.setObjectName(u"right_button")
        self.right_button.setFont(font1)

        self.gridLayout.addWidget(self.right_button, 1, 2, 1, 1)

        self.back_button = QPushButton(self.centralwidget)
        self.back_button.setObjectName(u"back_button")
        self.back_button.setFont(font1)

        self.gridLayout.addWidget(self.back_button, 2, 1, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1161, 24))
        self.menucommand = QMenu(self.menubar)
        self.menucommand.setObjectName(u"menucommand")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menucommand.menuAction())
        self.menucommand.addAction(self.actionOpen_Commnd_Window)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Main App", None))
        self.actionOpen_Commnd_Window.setText(QCoreApplication.translate("MainWindow", u"Open Commnd Window", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Radar", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Head Sarvo", None))
        self.neck_L_button.setText(QCoreApplication.translate("MainWindow", u"Left", None))
        self.neck_R_button.setText(QCoreApplication.translate("MainWindow", u"Right", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Advance", None))
        self.forward_button_2.setText(QCoreApplication.translate("MainWindow", u"Forward", None))
        self.left_button.setText(QCoreApplication.translate("MainWindow", u"Left", None))
        self.right_button.setText(QCoreApplication.translate("MainWindow", u"Right", None))
        self.back_button.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.menucommand.setTitle(QCoreApplication.translate("MainWindow", u"command", None))
    # retranslateUi

