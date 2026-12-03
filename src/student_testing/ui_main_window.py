# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QRadioButton, QSizePolicy,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(513, 327)
        MainWindow.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        MainWindow.setAcceptDrops(False)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_title = QLabel(self.centralwidget)
        self.label_title.setObjectName(u"label_title")

        self.verticalLayout.addWidget(self.label_title)

        self.label_name = QLabel(self.centralwidget)
        self.label_name.setObjectName(u"label_name")

        self.verticalLayout.addWidget(self.label_name)

        self.lineEdit_name = QLineEdit(self.centralwidget)
        self.lineEdit_name.setObjectName(u"lineEdit_name")

        self.verticalLayout.addWidget(self.lineEdit_name)

        self.label_question = QLabel(self.centralwidget)
        self.label_question.setObjectName(u"label_question")
        self.label_question.setWordWrap(True)

        self.verticalLayout.addWidget(self.label_question)

        self.radioButton_if = QRadioButton(self.centralwidget)
        self.radioButton_if.setObjectName(u"radioButton_if")

        self.verticalLayout.addWidget(self.radioButton_if)

        self.radioButton_for = QRadioButton(self.centralwidget)
        self.radioButton_for.setObjectName(u"radioButton_for")

        self.verticalLayout.addWidget(self.radioButton_for)

        self.radioButton_def = QRadioButton(self.centralwidget)
        self.radioButton_def.setObjectName(u"radioButton_def")

        self.verticalLayout.addWidget(self.radioButton_def)

        self.pushButton_check = QPushButton(self.centralwidget)
        self.pushButton_check.setObjectName(u"pushButton_check")

        self.verticalLayout.addWidget(self.pushButton_check)

        self.label_result = QLabel(self.centralwidget)
        self.label_result.setObjectName(u"label_result")

        self.verticalLayout.addWidget(self.label_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"TestGen", None))
        self.label_title.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u0441\u0442 \u043f\u043e \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u044e", None))
        self.label_name.setText(QCoreApplication.translate("MainWindow", u"\u0418\u043c\u044f \u0441\u0442\u0443\u0434\u0435\u043d\u0442\u0430:", None))
        self.label_question.setText(QCoreApplication.translate("MainWindow", u"\u041a\u0430\u043a\u043e\u0439 \u043e\u043f\u0435\u0440\u0430\u0442\u043e\u0440 \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u0443\u0435\u0442\u0441\u044f \u0434\u043b\u044f \u0441\u043e\u0437\u0434\u0430\u043d\u0438\u044f \u0443\u0441\u043b\u043e\u0432\u0438\u044f \u0432 Python?", None))
        self.radioButton_if.setText(QCoreApplication.translate("MainWindow", u"if", None))
        self.radioButton_for.setText(QCoreApplication.translate("MainWindow", u"for", None))
        self.radioButton_def.setText(QCoreApplication.translate("MainWindow", u"def", None))
        self.pushButton_check.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043e\u0442\u0432\u0435\u0442", None))
        self.label_result.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0434\u0435\u0441\u044c \u043f\u043e\u044f\u0432\u0438\u0442\u0441\u044f \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442", None))
    # retranslateUi

