import numpy as np

e = "-"

x_axis = 0
y_axis = 0
stuck_pieces = []
exit_status = 0


class Piece:
    def __init__(self, n1, n2, n3, n4, type, rotation_level):
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3
        self.n4 = n4
        self.type = type
        self.rotation_level = rotation_level


empty_grid = Piece(np.array([[0, 0]]), np.array([[0, 0]]), np.array([[0, 0]]), np.array([[0, 0]]), "empty", 0)


def generatePieceClass(letter):
    if letter == "O":
        return Piece(np.array([[5, y_axis]]), np.array([[6, y_axis]]),
                     np.array([[5, y_axis - 1]]), np.array([[6, y_axis - 1]]), "O", 0)
    elif letter == "I":
        return Piece(np.array([[5, y_axis]]), np.array([[5, y_axis - 1]]),
                     np.array([[5, y_axis - 2]]), np.array([[5, y_axis - 3]]), "I", 0)
    elif letter == "S":
        return Piece(np.array([[5, y_axis]]), np.array([[6, y_axis]]),
                     np.array([[4, y_axis - 1]]), np.array([[5, y_axis - 1]]), "S", 0)
    elif letter == "Z":
        return Piece(np.array([[5, y_axis]]), np.array([[6, y_axis]]),
                     np.array([[6, y_axis - 1]]), np.array([[7, y_axis - 1]]), "Z", 0)
    elif letter == "L":
        return Piece(np.array([[5, y_axis]]), np.array([[5, y_axis - 1]]),
                     np.array([[5, y_axis - 2]]), np.array([[6, y_axis - 2]]), "L", 0)
    elif letter == "J":
        return Piece(np.array([[6, y_axis]]), np.array([[6, y_axis - 1]]),
                     np.array([[6, y_axis - 2]]), np.array([[5, y_axis - 2]]), "J", 0)
    elif letter == "T":
        return Piece(np.array([[5, y_axis]]), np.array([[5, y_axis - 1]]),
                     np.array([[6, y_axis - 1]]), np.array([[5, y_axis - 2]]), "T", 0)


def moveDown(piece):
    piece_hit = []
    if piece.n1[0][1] != 1 and piece.n2[0][1] != 1 and piece.n3[0][1] != 1 and piece.n4[0][1] != 1:
        for i in range(len(stuck_pieces)):
            ht = (stuck_pieces[i][0] + 1, stuck_pieces[i][1] + 1)
            piece_hit.append(ht == (piece.n1[0][0], piece.n1[0][1]))
            piece_hit.append(ht == (piece.n2[0][0], piece.n2[0][1]))
            piece_hit.append(ht == (piece.n3[0][0], piece.n3[0][1]))
            piece_hit.append(ht == (piece.n4[0][0], piece.n4[0][1]))
        if any(piece_hit):
            gameover(piece)
        piece.n1 = piece.n1 + np.array([[0, -1]])
        piece.n2 = piece.n2 + np.array([[0, -1]])
        piece.n3 = piece.n3 + np.array([[0, -1]])
        piece.n4 = piece.n4 + np.array([[0, -1]])
        for i in range(len(stuck_pieces)):
            ht = (stuck_pieces[i][0] + 1, stuck_pieces[i][1] + 1)
            piece_hit.append(ht == (piece.n1[0][0], piece.n1[0][1]))
            piece_hit.append(ht == (piece.n2[0][0], piece.n2[0][1]))
            piece_hit.append(ht == (piece.n3[0][0], piece.n3[0][1]))
            piece_hit.append(ht == (piece.n4[0][0], piece.n4[0][1]))
        if any(piece_hit):
            hitGround(piece)
        if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
            hitGround(piece)


def moveLeft(piece):
    piece_hit = []
    if piece.n1[0][1] != 1 and piece.n2[0][1] != 1 and piece.n3[0][1] != 1 and piece.n4[0][1] != 1:
        if piece.n1[0][0] != 1 and piece.n2[0][0] != 1 and piece.n3[0][0] != 1 and piece.n4[0][0] != 1:
            piece.n1 = piece.n1 + np.array([[-1, -1]])
            piece.n2 = piece.n2 + np.array([[-1, -1]])
            piece.n3 = piece.n3 + np.array([[-1, -1]])
            piece.n4 = piece.n4 + np.array([[-1, -1]])
            for i in range(len(stuck_pieces)):
                ht = (stuck_pieces[i][0] + 1, stuck_pieces[i][1] + 1)
                piece_hit.append(ht == (piece.n1[0][0], piece.n1[0][1]))
                piece_hit.append(ht == (piece.n2[0][0], piece.n2[0][1]))
                piece_hit.append(ht == (piece.n3[0][0], piece.n3[0][1]))
                piece_hit.append(ht == (piece.n4[0][0], piece.n4[0][1]))
            if any(piece_hit):
                hitGround(piece)
            if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                hitGround(piece)
        else:
            moveDown(piece)
            if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                hitGround(piece)


def moveRight(piece):
    piece_hit = []
    if piece.n1[0][1] != 1 and piece.n2[0][1] != 1 and piece.n3[0][1] != 1 and piece.n4[0][1] != 1:
        if piece.n1[0][0] != x_axis and piece.n2[0][0] != x_axis and piece.n3[0][0] != x_axis and piece.n4[0][0] != x_axis:
            piece.n1 = piece.n1 + np.array([[1, -1]])
            piece.n2 = piece.n2 + np.array([[1, -1]])
            piece.n3 = piece.n3 + np.array([[1, -1]])
            piece.n4 = piece.n4 + np.array([[1, -1]])
            for i in range(len(stuck_pieces)):
                ht = (stuck_pieces[i][0] + 1, stuck_pieces[i][1] + 1)
                piece_hit.append(ht == (piece.n1[0][0], piece.n1[0][1]))
                piece_hit.append(ht == (piece.n2[0][0], piece.n2[0][1]))
                piece_hit.append(ht == (piece.n3[0][0], piece.n3[0][1]))
                piece_hit.append(ht == (piece.n4[0][0], piece.n4[0][1]))
            if any(piece_hit):
                hitGround(piece)
            if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                hitGround(piece)
        else:
            moveDown(piece)


def moveRotate(piece):
    if piece.n1[0][1] != 1 and piece.n2[0][1] != 1 and piece.n3[0][1] != 1 and piece.n4[0][1] != 1:
        if piece.type == "O":
            moveDown(piece)
            if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                hitGround(piece)
        elif piece.type == "I":
            if piece.rotation_level == 0:
                piece.n1 = piece.n1 + np.array([[-1, 0]])
                piece.n2 = piece.n2 + np.array([[0, 1]])
                piece.n3 = piece.n3 + np.array([[1, 2]])
                piece.n4 = piece.n4 + np.array([[2, 3]])
                piece.rotation_level = 1
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 1:
                piece.n1 = piece.n1 + np.array([[1, 0]])
                piece.n2 = piece.n2 + np.array([[0, -1]])
                piece.n3 = piece.n3 + np.array([[-1, -2]])
                piece.n4 = piece.n4 + np.array([[-2, -3]])
                piece.rotation_level = 0
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
        elif piece.type == "S":
            if piece.rotation_level == 0:
                piece.n2 = piece.n2 + np.array([[0, -1]])
                piece.n3 = piece.n3 + np.array([[1, 0]])
                piece.n4 = piece.n4 + np.array([[1, -1]])
                piece.rotation_level = 1
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 1:
                piece.n2 = piece.n2 + np.array([[0, 1]])
                piece.n3 = piece.n3 + np.array([[-1, 0]])
                piece.n4 = piece.n4 + np.array([[-1, 1]])
                piece.rotation_level = 0
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
        elif piece.type == "Z":
            if piece.rotation_level == 0:
                piece.n1 = piece.n1 + np.array([[1, 0]])
                piece.n2 = piece.n2 + np.array([[0, -1]])
                piece.n3 = piece.n3 + np.array([[-1, 0]])
                piece.n4 = piece.n4 + np.array([[-2, -1]])
                piece.rotation_level = 1
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 1:
                piece.n1 = piece.n1 + np.array([[-1, 0]])
                piece.n2 = piece.n2 + np.array([[0, 1]])
                piece.n3 = piece.n3 + np.array([[1, 0]])
                piece.n4 = piece.n4 + np.array([[2, 1]])
                piece.rotation_level = 0
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
        if piece.type == "L":
            if piece.rotation_level == 0:
                piece.n1 = piece.n1 + np.array([[-1, -1]])
                piece.n3 = piece.n3 + np.array([[1, 1]])
                piece.n4 = piece.n4 + np.array([[0, 2]])
                piece.rotation_level = 1
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 1:
                piece.n1 = piece.n1 + np.array([[1, 1]])
                piece.n2 = piece.n2 + np.array([[1, 1]])
                piece.n4 = piece.n4 + np.array([[0, -2]])
                piece.rotation_level = 2
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 2:
                piece.n3 = piece.n3 + np.array([[1, 1]])
                piece.n4 = piece.n4 + np.array([[-1, 1]])
                piece.rotation_level = 3
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 3:
                piece.n2 = piece.n2 + np.array([[-1, 2]])
                piece.n3 = piece.n3 + np.array([[-2, 1]])
                piece.n4 = piece.n4 + np.array([[-1, 1]])
                piece.rotation_level = 0
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
        elif piece.type == "J":
            if piece.rotation_level == 0:
                piece.n3 = piece.n3 + np.array([[-1, 2]])
                piece.n4 = piece.n4 + np.array([[-1, 2]])
                piece.rotation_level = 1
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 1:
                piece.n1 = piece.n1 + np.array([[-1, 0]])
                piece.n2 = piece.n2 + np.array([[-1, 0]])
                piece.n3 = piece.n3 + np.array([[1, 0]])
                piece.n4 = piece.n4 + np.array([[1, -2]])
                piece.rotation_level = 2
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 2:
                piece.n3 = piece.n3 + np.array([[1, -1]])
                piece.n4 = piece.n4 + np.array([[1, 1]])
                piece.rotation_level = 3
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 3:
                piece.n1 = piece.n1 + np.array([[1, 0]])
                piece.n2 = piece.n2 + np.array([[1, 0]])
                piece.n3 = piece.n3 + np.array([[-1, 2]])
                piece.n4 = piece.n4 + np.array([[-1, 0]])
                piece.rotation_level = 0
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
        elif piece.type == "T":
            if piece.rotation_level == 0:
                piece.n4 = piece.n4 + np.array([[-1, 1]])
                piece.rotation_level = 1
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 1:
                piece.n1 = piece.n1 + np.array([[1, 0]])
                piece.n2 = piece.n2 + np.array([[1, 0]])
                piece.n3 = piece.n3 + np.array([[0, -1]])
                piece.n4 = piece.n4 + np.array([[1, 0]])
                piece.rotation_level = 2
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 2:
                piece.n3 = piece.n3 + np.array([[1, 2]])
                piece.n4 = piece.n4 + np.array([[0, 1]])
                piece.rotation_level = 3
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)
            elif piece.rotation_level == 3:
                piece.n1 = piece.n1 + np.array([[-1, 0]])
                piece.n2 = piece.n2 + np.array([[-1, 0]])
                piece.n3 = piece.n3 + np.array([[-1, -1]])
                piece.n4 = piece.n4 + np.array([[0, -2]])
                piece.rotation_level = 0
                moveDown(piece)
                if piece.n1[0][1] == 1 or piece.n2[0][1] == 1 or piece.n3[0][1] == 1 or piece.n4[0][1] == 1:
                    hitGround(piece)


def printGrid(piece):
#    print("printGrid is on")
    y = y_axis
    while y > 0:
        if y == piece.n1[0][1] or y == piece.n2[0][1] or y == piece.n3[0][1] or y == piece.n4[0][1]:
            for x in range(x_axis):
                if x < x_axis - 1:
                    if (x + 1 == piece.n1[0][0] and y == piece.n1[0][1]) or \
                            (x + 1 == piece.n2[0][0] and y == piece.n2[0][1]) or \
                            (x + 1 == piece.n3[0][0] and y == piece.n3[0][1]) or \
                            (x + 1 == piece.n4[0][0] and y == piece.n4[0][1]):
                        print("0" + " ", end="")
                    else:
                        print(e + " ", end="")
                elif x == 9:
                    if (x + 1 == piece.n1[0][0] and y == piece.n1[0][1]) or \
                            (x + 1 == piece.n2[0][0] and y == piece.n2[0][1]) or \
                            (x + 1 == piece.n3[0][0] and y == piece.n3[0][1]) or \
                            (x + 1 == piece.n4[0][0] and y == piece.n4[0][1]):
                        print("0")
                    else:
                        print(e)
            y = y - 1
        else:
            for _ in range(x_axis - 1):
                print(e + " ", end="")
            print(e)
            y = y - 1


def printGrid2(stuck_pieces, next_piece):
    if next_piece == 0:
#        print("printGrid2 is on")
        y = y_axis
        stuck_pieces_len = len(stuck_pieces)
        while y > 0:
            y_bool_list = []
            for i in range(stuck_pieces_len):
                yp = stuck_pieces[i][1]
                y_bool_list.append(y == yp)
            if any(y_bool_list):
                x_index = 0
                while x_index < x_axis:
                    bool_list = []
                    if x_index < x_axis - 1:
                        for x in range(stuck_pieces_len):
                            xp = stuck_pieces[x][0]
                            bool_list.append(xp == x_index)
                        if any(bool_list):
                            if (x_index, y) in stuck_pieces:
                                print("0" + " ", end="")
                                x_index = x_index + 1
                            else:
                                print(e + " ", end="")
                                x_index = x_index + 1
                        else:
                            print(e + " ", end="")
                            x_index = x_index + 1
                    elif x_index < x_axis:
                        for x in range(stuck_pieces_len):
                            xp = stuck_pieces[x][0]
                            bool_list.append(xp == x_index)
                        if any(bool_list):
                            if (x_index, y) in stuck_pieces:
                                print("0")
                                x_index = x_index + 1
                            else:
                                print(e)
                                x_index = x_index + 1
                        else:
                            print(e)
                            x_index = x_index + 1
                y = y - 1
            else:
                for _ in range(x_axis - 1):
                    print(e + " ", end="")
                print(e)
                y = y - 1
    else:
#        print("printGrid2 else is on")
        y = y_axis
        stuck_pieces_len = len(stuck_pieces)
        while y > 0:
            y_bool_list = []
            for i in range(stuck_pieces_len):
                yp = stuck_pieces[i][1]
                y_bool_list.append(y == yp)
            if any(y_bool_list) or y == next_piece.n1[0][1] or y == next_piece.n2[0][1] or y == next_piece.n3[0][1] or y == next_piece.n4[0][1]:
                x_index = 0
                while x_index < x_axis:
                    bool_list = []
                    if x_index < x_axis - 1:
                        for x in range(stuck_pieces_len):
                            xp = stuck_pieces[x][0]
                            bool_list.append(xp == x_index)
                        if any(bool_list) or (x_index + 1 == next_piece.n1[0][0]) or \
                            (x_index + 1 == next_piece.n2[0][0]) or \
                            (x_index + 1 == next_piece.n3[0][0]) or \
                            (x_index + 1 == next_piece.n4[0][0]):
                            if ((x_index, y) in stuck_pieces) or (x_index + 1, y) == (next_piece.n1[0][0], next_piece.n1[0][1]) or (x_index + 1, y) == (next_piece.n2[0][0], next_piece.n2[0][1]) or (x_index + 1, y) == (next_piece.n3[0][0], next_piece.n3[0][1]) or (x_index + 1, y) == (next_piece.n4[0][0], next_piece.n4[0][1]):
                                print("0" + " ", end="")
                                x_index = x_index + 1
                            else:
                                print(e + " ", end="")
                                x_index = x_index + 1
                        else:
                            print(e + " ", end="")
                            x_index = x_index + 1
                    elif x_index < x_axis:
                        for x in range(stuck_pieces_len):
                            xp = stuck_pieces[x][0]
                            bool_list.append(xp == x_index)
                        if any(bool_list) or (x_index + 1 == next_piece.n1[0][0]) or \
                            (x_index + 1 == next_piece.n2[0][0]) or \
                            (x_index + 1 == next_piece.n3[0][0]) or \
                            (x_index + 1 == next_piece.n4[0][0]):
                            if ((x_index, y) in stuck_pieces) or (x_index + 1, y) == (next_piece.n1[0][0], next_piece.n1[0][1]) or (x_index + 1, y) == (next_piece.n2[0][0], next_piece.n2[0][1]) or (x_index + 1, y) == (next_piece.n3[0][0], next_piece.n3[0][1]) or (x_index + 1, y) == (next_piece.n4[0][0], next_piece.n4[0][1]):
                                print("0")
                                x_index = x_index + 1
                            else:
                                print(e)
                                x_index = x_index + 1
                        else:
                            print(e)
                            x_index = x_index + 1
                y = y - 1
            else:
                for _ in range(x_axis - 1):
                    print(e + " ", end="")
                print(e)
                y = y - 1
status = 0
def hitGround(first_piece):
    global status
    if status == 0:
        status = 1
        printGrid(first_piece)
        print("")
        continueGame(first_piece)
    if status == 1:
        printGrid2(stuck_pieces, first_piece)
        print("")
        continueGame2(first_piece)


def mainMenu():
    global x_axis
    global y_axis
    grid_size = input()
    x_axis = int(grid_size.split(" ")[0])
    y_axis = int(grid_size.split(" ")[1])
    newgame()


def newgame():
    down = "down"
    left = "left"
    right = "right"
    rotate = "rotate"
    piece = "piece"
    printGrid(empty_grid)
    print("")
    action = input().lower()
    if action == piece:
        first_letter = input().upper()
        first_piece = generatePieceClass(first_letter)
        printGrid(first_piece)
        print("")
        while True:
            if exit_status == 0:
                action = input()
                if action == down:
                    moveDown(first_piece)
                    if exit_status == 0:
                        printGrid(first_piece)
                        print("")
                elif action == left:
                    moveLeft(first_piece)
                    if exit_status == 0:
                        printGrid(first_piece)
                        print("")
                elif action == right:
                    moveRight(first_piece)
                    if exit_status == 0:
                        printGrid(first_piece)
                        print("")
                elif action == rotate:
                    moveRotate(first_piece)
                    if exit_status == 0:
                        printGrid(first_piece)
                        print("")
                elif action == "exit":
                    break
            elif exit_status == 1:
                break
    elif action == "exit":
        pass
    else:
        print("invalid command")
        newgame()


def continueGame(current_piece):
    down = "down"
    left = "left"
    right = "right"
    rotate = "rotate"
    piece = "piece"
    stuck_pieces.append((current_piece.n1[0][0] - 1, current_piece.n1[0][1]))
    stuck_pieces.append((current_piece.n2[0][0] - 1, current_piece.n2[0][1]))
    stuck_pieces.append((current_piece.n3[0][0] - 1, current_piece.n3[0][1]))
    stuck_pieces.append((current_piece.n4[0][0] - 1, current_piece.n4[0][1]))
    #    print(stuck_pieces)
    while True:
        user_input = input()
        if user_input == down or user_input == left or user_input == right or user_input == rotate:
            printGrid2(stuck_pieces, 0)
            print("")
        elif user_input == piece:
            next_piece_letter = input().upper()
            next_piece = generatePieceClass(next_piece_letter)
            printGrid2(stuck_pieces, next_piece)
            print("")
            while True:
                action = input()
                if action == down:
                    moveDown(next_piece)
                    printGrid2(stuck_pieces, next_piece)
                    print("")
                elif action == left:
                    moveLeft(next_piece)
                    printGrid2(stuck_pieces, next_piece)
                    print("")
                elif action == right:
                    moveRight(next_piece)
                    printGrid2(stuck_pieces, next_piece)
                    print("")
                elif action == rotate:
                    moveRotate(next_piece)
                    printGrid2(stuck_pieces, next_piece)
                    print("")
                elif action == "exit":
                    exit()
        elif user_input == "break":
            print("too soon!")


        elif user_input == "exit":
            global exit_status
            exit_status = 1
            exit()

def continueGame2(current_piece):
    down = "down"
    left = "left"
    right = "right"
    rotate = "rotate"
    piece = "piece"
    if current_piece != 0:
        stuck_pieces.append((current_piece.n1[0][0] - 1, current_piece.n1[0][1]))
        stuck_pieces.append((current_piece.n2[0][0] - 1, current_piece.n2[0][1]))
        stuck_pieces.append((current_piece.n3[0][0] - 1, current_piece.n3[0][1]))
        stuck_pieces.append((current_piece.n4[0][0] - 1, current_piece.n4[0][1]))
    #    print(stuck_pieces)
    while True:
        user_input = input()
        if user_input == down or user_input == left or user_input == right or user_input == rotate:
            printGrid2(stuck_pieces, 0)
            print("")
        elif user_input == piece:
            next_piece_letter = input().upper()
            next_piece = generatePieceClass(next_piece_letter)
            printGrid2(stuck_pieces, next_piece)
            print("")
            check_y = []
            for c in range(len(stuck_pieces)):
                mxm = stuck_pieces[c][1]
                check_y.append(mxm == next_piece.n1[0][1])
                check_y.append(mxm == next_piece.n2[0][1])
                check_y.append(mxm == next_piece.n3[0][1])
                check_y.append(mxm == next_piece.n4[0][1])
            if any(check_y):
                gameover(next_piece)
            else:
                while True:
                    action = input()
                    if action == down:
                        moveDown(next_piece)
                        printGrid2(stuck_pieces, next_piece)
                        print("")
                    elif action == left:
                        moveLeft(next_piece)
                        printGrid2(stuck_pieces, next_piece)
                        print("")
                    elif action == right:
                        moveRight(next_piece)
                        printGrid2(stuck_pieces, next_piece)
                        print("")
                    elif action == rotate:
                        moveRotate(next_piece)
                        printGrid2(stuck_pieces, next_piece)
                        print("")
                    elif action == "exit":
                        exit()
        elif user_input == "break":
            breakpieces(current_piece)

        elif user_input == "exit":
            global exit_status
            exit_status = 1
            exit()

def breakpieces(current_piece):
    global stuck_pieces
    rows_to_trim = filled_rows()
    row = 0
    while row < rows_to_trim:
        new_stuck_pieces = []
        for i in range(len(stuck_pieces)):
            new_stuck_pieces.append((stuck_pieces[i][0], stuck_pieces[i][1] - 1))
        stuck_pieces = new_stuck_pieces
        row = row + 1
    printGrid2(stuck_pieces, 0)
    print("")
    continueGame2(0)

def filled_rows():
    checking = []
    filled_rows = 0
    y_row_being_checked = y_axis
    while y_row_being_checked > 0:
        x_column_being_checked = 0
        while x_column_being_checked < x_axis:
            checking = []
            checking.append((x_column_being_checked, y_row_being_checked) in stuck_pieces)
            x_column_being_checked = x_column_being_checked + 1
        if all(checking):
            filled_rows = filled_rows + 1
            y_row_being_checked = y_row_being_checked - 1
        else:
            y_row_being_checked = y_row_being_checked - 1
    return filled_rows

def gameover(piece):
    printGrid2(stuck_pieces, piece)
    print("")
    print("Game Over!")
    exit()

mainMenu()
