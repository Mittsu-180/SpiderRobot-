# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'CommandWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QLabel,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(574, 429)
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(100000, 60))
        font = QFont()
        font.setFamilies([u"Hiragino Maru Gothic ProN"])
        font.setPointSize(20)
        font.setBold(False)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.wink_button = QPushButton(Dialog)
        self.wink_button.setObjectName(u"wink_button")
        font1 = QFont()
        font1.setFamilies([u"Hiragino Maru Gothic ProN"])
        self.wink_button.setFont(font1)

        self.gridLayout.addWidget(self.wink_button, 3, 0, 1, 1)

        self.std1_button = QPushButton(Dialog)
        self.std1_button.setObjectName(u"std1_button")
        self.std1_button.setFont(font1)

        self.gridLayout.addWidget(self.std1_button, 0, 1, 1, 1)

        self.std3_button = QPushButton(Dialog)
        self.std3_button.setObjectName(u"std3_button")
        self.std3_button.setFont(font1)

        self.gridLayout.addWidget(self.std3_button, 2, 1, 1, 1)

        self.sithome_button = QPushButton(Dialog)
        self.sithome_button.setObjectName(u"sithome_button")
        self.sithome_button.setFont(font1)

        self.gridLayout.addWidget(self.sithome_button, 1, 0, 1, 1)

        self.std2_button = QPushButton(Dialog)
        self.std2_button.setObjectName(u"std2_button")
        self.std2_button.setFont(font1)

        self.gridLayout.addWidget(self.std2_button, 1, 1, 1, 1)

        self.twist_button = QPushButton(Dialog)
        self.twist_button.setObjectName(u"twist_button")
        self.twist_button.setFont(font1)

        self.gridLayout.addWidget(self.twist_button, 3, 1, 1, 1)

        self.sdhome_button = QPushButton(Dialog)
        self.sdhome_button.setObjectName(u"sdhome_button")
        self.sdhome_button.setFont(font1)

        self.gridLayout.addWidget(self.sdhome_button, 0, 0, 1, 1)

        self.downaction_Button = QPushButton(Dialog)
        self.downaction_Button.setObjectName(u"downaction_Button")
        self.downaction_Button.setFont(font1)

        self.gridLayout.addWidget(self.downaction_Button, 2, 0, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"ActionButton", None))
        self.wink_button.setText(QCoreApplication.translate("Dialog", u"Wink", None))
        self.std1_button.setText(QCoreApplication.translate("Dialog", u"Stand1", None))
        self.std3_button.setText(QCoreApplication.translate("Dialog", u"Stand3", None))
        self.sithome_button.setText(QCoreApplication.translate("Dialog", u"SitHome", None))
        self.std2_button.setText(QCoreApplication.translate("Dialog", u"Stand2", None))
        self.twist_button.setText(QCoreApplication.translate("Dialog", u"Twist", None))
        self.sdhome_button.setText(QCoreApplication.translate("Dialog", u"StandHome", None))
        self.downaction_Button.setText(QCoreApplication.translate("Dialog", u"Downaction", None))
    # retranslateUi

