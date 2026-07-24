from PySide6.QtWidgets import *
from PySide6.QtGui import QFont

board = []
font = QFont("Arial", 40)
currentPlayer = 'X'
winner = None

def initial_board(layout):
    for i in range(9):
        button = QPushButton("-")
        button.setFont(font)
        button.clicked.connect(lambda checked,i=i :play_and_switch(i))
        
        #print(i)
        if i < 3:
            layout.addWidget(button,0,i)
        elif i > 2 and i < 6:
            layout.addWidget(button,1,i-3)
        elif i > 5:
            layout.addWidget(button,2,i-6)
        board.append(button)
        #print(board)


def play_and_switch(btn):
    global currentPlayer
    print(btn)
    if board[btn].text() == "-":
        board[btn].setText(currentPlayer)
        #print(board[btn], currentPlayer)
        check_win()
        check_tie()
        if currentPlayer == 'X':
            currentPlayer = 'O'
        else:
            currentPlayer = 'X'

def check_vert_win():
    global winner
    if board[0].text() == board[1].text() == board[2].text() and board[0].text() != "-":
        winner = board[0].text()
        return True
    elif board[3].text() == board[4].text() == board[5].text() and board[3].text() != "-":
        winner = board[3].text()
        return True
    elif board[6].text() == board[7].text() == board[8].text() and board[6].text() != "-":
        winner = board[6].text()
        return True
    else:
        return False

def check_horiz_win():
    global winner
    if board[0].text() == board[3].text() == board[6].text() and board[0].text() != "-":
        winner = board[0].text()
        return True
    elif board[1].text() == board[4].text() == board[7].text() and board[1].text() != "-":
        winner = board[1].text()
        return True
    elif board[2].text() == board[5].text() == board[8].text() and board[2].text() != "-":
        winner = board[2].text()
        return True
    else:
        return False

def check_diag_win():
    global winner
    if board[0].text() == board[4].text() == board[8].text() and board[0].text() != "-":
        winner = board[0].text()
        return True
    elif board[2].text() == board[4].text() == board[6].text() and board[2].text() != "-":
        winner = board[2].text()
        return True
    else:
        return False

def check_win():
    if check_vert_win() or check_horiz_win() or check_diag_win():
        for i in range(9):
            board[i].setDisabled(True)
        print("Winner:",winner)
        return True

def check_board_full():
    for i in range(9):
        if board[i] == "-":
            continue
        else:
            return False
    return True

def check_tie():
    if not (check_win()) and check_board_full():
        for i in range(9):
            board[i].setDisabled(True)
            print("It is Tie")
        return True

app = QApplication()
window = QWidget()
layout = QGridLayout()

initial_board(layout)

window.setLayout(layout)
window.setWindowTitle("TicTacToe!")
window.show()
app.exec()