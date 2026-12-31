from array import array
import os

#colors need to be tested but for now this is fine to look at
red :str = "FF0000"
green :str = "00FF00"
blue :str = "0000FF"
teal :str = "00FFFF"
yellow :str = "FFFF00"
white :str = "FFFFFF"
black :str = "000000"



# From HEX RGB color format to a [255, 255, 255] format
def toHex (color):
	return [int(color[i:i + 2], 16) for i in range(0, len(color), 2)]


	
capture = toHex(red)
move = toHex(yellow)
lift = toHex(green)
sqblack = toHex(black)
sqwhite = toHex(white)



# The 64 square arangment of the classic checker board style
def lightCheckerBoard64():
	board = ["" for _ in range(64)]
	for i in range(len(board)):
		if i % 2 == 0:
			if 8 <= i < 16:
				board[i] = sqwhite
			elif 24 <= i <32:
				board[i] = sqwhite
			elif 40 <= i <48:
				board[i] = sqwhite
			elif 56 <= i < 64:
				board[i] = sqwhite	 
			else:	
				board[i] = sqblack
		if i % 2 == 1:
			if 8 <= i < 16:
				board[i] = sqblack
			elif 24 <= i <32:
				board[i] = sqblack
			elif 40 <= i <48:
				board[i] = sqblack
			elif 56 <= i < 64:
				board[i] = sqblack	 
			else:	
				board[i] = sqwhite
	return board



# Doubles the 64 array to 128
def ledToSend(array):
	led128 = ["" for _ in range(128)]
	for i in range(len(array)):
		if i < 8:
			led128[i] = array[i]
			led128[15-i] = array[i]
		elif 7 < i < 16:
			led128[8+i] = array[i]
			led128[39-i] = array[i]
		elif 15 < i < 24:
			led128[16+i] = array[i]
			led128[63-i] = array[i]
		elif 23 < i < 32:
			led128[24+i] = array[i]
			led128[87-i] = array[i]
		elif 31 < i < 40:
			led128[32+i] = array[i]
			led128[111-i] = array[i]
		elif 39 < i < 48:
			led128[40+i] = array[i]
			led128[135-i] = array[i]
		elif 47 < i < 56:
			led128[48+i] = array[i]
			led128[159-i] = array[i]
		else:
			led128[56+i] = array[i]
			led128[183-i] = array[i]
	return led128



# Algebraic notation converted to the index number needed
def location(square):
	files = "abcdefgh"
	ranks = "12345678"

	# Must be exactly a file letter followed by a rank number, like "e4".
	if not isinstance(square, str) or len(square) != 2:
		return None
	fileLetter = square[0].lower()
	rankDigit = square[1]
	if fileLetter not in files or rankDigit not in ranks:
		return None

	alg :int = files.index(fileLetter)    # a=0, b=1 ... h=7
	index :int = int(rankDigit) - 1       # rank 1 = row 0 ... rank 8 = row 7
	index = index * 8 + alg
	return index

def indexToAlg(index):
	lettering = "ABCDEFGH"
	letter = index % 8
	number :int = (index - letter) // 8 + 1
	print("Last piece moved:", lettering[letter] + str(number))
	

# Standard starting position of the chess pieces	
def defaultBoard():
	pieceLocation = ["" for _ in range(64)]
	
	#Test Pieces
	pieceLocation[60] = "bK"
	pieceLocation[52] = "bR"
	pieceLocation[53] = "bR"
	pieceLocation[4] = "wK"
	pieceLocation[12] = "wR"
	
	'''
	pieceLocation[0] = "wR"
	pieceLocation[1] = "wN"
	pieceLocation[2] = "wB"
	pieceLocation[3] = "wQ"
	pieceLocation[4] = "wK"
	pieceLocation[5] = "wB"
	pieceLocation[6] = "wN"
	pieceLocation[7] = "wR"
	pieceLocation[8] = "wP"
	pieceLocation[9] = "wP"
	pieceLocation[10] = "wP"
	pieceLocation[11] = "wP"
	pieceLocation[12] = "wP"
	pieceLocation[13] = "wP"
	pieceLocation[14] = "wP"
	pieceLocation[15] = "wP"
	
	
	
	pieceLocation[63] = "bR"
	pieceLocation[62] = "bN"
	pieceLocation[61] = "bB"
	pieceLocation[60] = "bK"
	pieceLocation[59] = "bQ"
	pieceLocation[58] = "bB"
	pieceLocation[57] = "bN"
	pieceLocation[56] = "bR"
	pieceLocation[55] = "bP"
	pieceLocation[54] = "bP"
	pieceLocation[53] = "bP"
	pieceLocation[52] = "bP"
	pieceLocation[51] = "bP"
	pieceLocation[50] = "bP"
	pieceLocation[49] = "bP"
	pieceLocation[48] = "bP"
	'''
	return pieceLocation

# Initializing the board lighting. Probably would be easier as a single function	
boardLight64 = lightCheckerBoard64()
boardLight128 = ledToSend(boardLight64)

boardState = defaultBoard()

#Just in case it is needed
def kingLocation(piece, board):
	place :int
	
	for i in range(len(board)):
		if board[i] == piece:
			place = i
			return place



# Recorded as an index		
lastMoved :int = 0

# What am I even doing here?
def pieceIdentify(index):
	pieceLocality = boardState[index]
	
	return pieceLocality
	
def testpieceIdentify(index, board):
	pieceLocality = board[index]
	
	return pieceLocality	


def colorChecker(name):
	pieceColor = name[0]
	return pieceColor


def askSquare(prompt):
	while True:
		answer = input(prompt).strip()
		try:
			sqConvert = location(answer)
			square = int(sqConvert)
		except ValueError:
			print("Please enter a whole number from 0 to 63.")
			continue
		if 0 <= square <= 63:
			return square
		print("That square is off the board. Please enter 0 to 63.")
 
 


gameturn = "w"

#Fuck
def liftedLegalMoves(where, turn, past):
	
	lastMoved = past
	legalMoves = [sqblack for _ in range(64)]
	illegalMoves = [sqblack for _ in range(64)]
	piece = pieceIdentify(where)
	legalMoves[where] = lift
	boardLeftEdge = [0, 8, 16, 24, 32, 40, 48, 56]
	boardRightEdge = [7, 15, 23, 31, 39, 47, 55, 63]
	boardTopEdge = [56, 57, 58, 59, 60, 61, 62 ,63]
	boardBottomEdge = [0, 1, 2, 3, 4, 5, 6, 7]
	
	
	if piece == "":
		print("There is no piece on square", where)
		return

	#Pawn
	if piece[1] == "P":
		if piece[0] == "w" and where not in boardTopEdge:
			if pieceIdentify(where + 8) == "":
				if kingCheck(where, where+8, boardState):
					legalMoves[where + 8] = move
				if 7 < where < 16 :
					if pieceIdentify(where + 16) == "":
						if kingCheck(where, where+16, boardState):
							legalMoves[where + 16] = move
			if where not in boardLeftEdge:
				if pieceIdentify(where + 7) != "":
					if colorChecker(pieceIdentify(where + 7)) == "b":
						if kingCheck(where, where+7, boardState):
							legalMoves[where + 7] = capture
			if where not in boardRightEdge:
				if pieceIdentify(where + 9) != "":
					if colorChecker(pieceIdentify(where + 9)) == "b":
						if kingCheck(where, where+9, boardState):
							legalMoves[where + 9] = capture					
	
	#Black Pawn		
		if piece[0] == "b" and where not in boardBottomEdge:
			if pieceIdentify(where - 8) == "":
				if kingCheck(where, where-8, boardState):
					legalMoves[where - 8] = move
				if 47 < where < 56 :
					if pieceIdentify(where - 16) == "":
						if kingCheck(where, where-16, boardState):
							legalMoves[where - 16] = move
			if where not in boardLeftEdge:
				if pieceIdentify(where - 9) != "":
					if colorChecker(pieceIdentify(where - 9)) == "w":
						if kingCheck(where, where-9, boardState):
							legalMoves[where - 9] = capture
			if where not in boardRightEdge:
				if pieceIdentify(where - 7) != "":
					if colorChecker(pieceIdentify(where - 7)) == "w":
						if kingCheck(where, where-7, boardState):
							legalMoves[where - 7] = capture	
	
	#Rook
	if piece[1] == "R":
		#UP
		square = where
		while square not in boardTopEdge:
			square = square + 8
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
		
		#LEFT
		square = where
		while square not in boardLeftEdge:
			square -= 1
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break

		#RIGHT
		square = where
		while square not in boardRightEdge:
			square += 1
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
			
		#DOWN
		square = where
		while square not in boardBottomEdge:
			square = square - 8
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
	
	#Knight
	if piece[1] == "N":
		square = where
		jumps = [-17, -15, -10, -6, 6, 10, 15, 17]
		
		nLeftEdge = [17, 25, 33, 41]
		nRightEdge = [22, 30, 38, 46]
		nTopEdge = [50, 51, 52, 53]
		nBottomEdge = [10, 11, 12, 13]
		
		nBoardLeft = [16, 24, 32, 40]
		nBoardRight = [23, 31, 39, 47]
		nBoardTop = [58, 59, 60, 61]
		nBoardBottom = [2, 3, 4, 5]
		
		nBottomLeft = [0, 1, 8]
		nBottomRight = [6, 7, 15]
		nTopLeft = [48, 56, 57]
		nTopRight = [55, 62, 63]
		
		centerSquares = [18, 19, 20, 21, 26, 27, 28, 29, 34, 35, 36, 37, 42, 43, 44, 45]
		
		for i in range(len(jumps)):			
			if square in centerSquares:
				if pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			
			#Center Edge Squares
			elif square in nLeftEdge:
				if i in {2, 4}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square in nRightEdge:
				if i in {3, 5}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square in nTopEdge:
				if i in {6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square in nBottomEdge:
				if i in {0, 1}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
									
			#Board Edge Squares
			elif square in nBoardLeft:
				if i in {0, 2, 4, 6}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square in nBoardRight:
				if i in {1, 3, 5, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square in nBoardBottom:
				if i in {0, 1, 2, 3}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square in nBoardTop:
				if i in {4, 5, 6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			
			
			#Center Corners
			elif square == 9:
				if i in {0, 1, 2, 4}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square == 14:
				if i in {0, 1, 3, 5}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square == 49:
				if i in {2, 4, 6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			elif square == 54:
				if i in {3, 5, 6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
					if kingCheck(where, square + jumps[i], boardState):
						legalMoves[square + jumps[i]] = capture
			
			#Board Corners
			elif square in nBottomLeft:
				if i in {0, 1, 2, 4}:
					continue
				if square == 0:
					if i in {3, 6}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 1:
					if i in {3}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 8:
					if i in {6}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
			
			elif square in nBottomRight:
				if i in {0, 1, 3, 5}:
					continue
				if square == 7:
					if i in {2, 7}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 6:
					if i in {2}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 15:
					if i in {7}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
			
			elif square in nTopLeft:
				if i in {2, 4, 6, 7}:
					continue
				if square == 56:
					if i in {0, 5}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 48:
					if i in {0}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 57:
					if i in {5}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
			elif square in nTopRight:
				if i in {3, 5, 6, 7}:
					continue
				if square == 63:
					if i in {1, 4}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 62:
					if i in {4}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
				if square == 55:
					if i in {1}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[0]:
						if kingCheck(where, square + jumps[i], boardState):
							legalMoves[square + jumps[i]] = capture
								
	#Bishop
	if piece[1] == "B":
		bBottomRight = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 39, 47, 55, 63]
		bBottomLeft = [0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 24, 32, 40, 48, 56]
		bTopRight = [7, 15, 23, 31, 39, 47, 55, 56, 57, 58, 59, 60, 61, 62 ,63]
		bTopLeft = [0, 8, 16, 24, 32, 40, 48, 56, 57, 58, 59, 60, 61, 62 ,63]
		
		square = where
		while square not in bBottomRight:
			square = square -7
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break	
		square = where
		while square not in bBottomLeft:
			square = square -9
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):	
					legalMoves[square] = capture
			break
		square = where
		while square not in bTopRight:
			square = square +9
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
		square = where
		while square not in bTopLeft:
			square = square +7
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
		
	#Queen
	if piece[1] == "Q":
		bBottomRight = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 39, 47, 55, 63]
		bBottomLeft = [0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 24, 32, 40, 48, 56]
		bTopRight = [7, 15, 23, 31, 39, 47, 55, 56, 57, 58, 59, 60, 61, 62 ,63]
		bTopLeft = [0, 8, 16, 24, 32, 40, 48, 56, 57, 58, 59, 60, 61, 62 ,63]
		
		square = where
		while square not in bBottomRight:
			square = square -7
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break	
		square = where
		while square not in bBottomLeft:
			square = square -9
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):	
					legalMoves[square] = capture
			break
		square = where
		while square not in bTopRight:
			square = square +9
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
		square = where
		while square not in bTopLeft:
			square = square +7
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
		
		#UP ---------------------------------------------
		square = where
		while square not in boardTopEdge:
			square = square + 8
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
		
		#LEFT
		square = where
		while square not in boardLeftEdge:
			square -= 1
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break

		#RIGHT
		square = where
		while square not in boardRightEdge:
			square += 1
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
			
		#DOWN
		square = where
		while square not in boardBottomEdge:
			square = square - 8
			target = pieceIdentify(square)
			if target == "":
				if kingCheck(where, square, boardState):
					legalMoves[square] = move
				continue
			if colorChecker(target) != piece[0]:
				if kingCheck(where, square, boardState):
					legalMoves[square] = capture
			break
	
	#King
	if piece[1] == "K":
		kMove = [-9, -8, -7, -1, 1, 7, 8, 9]
		notCenter = [0, 1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 23, 24, 31, 32, 39, 40, 47, 48, 55, 56, 57, 58, 59, 60, 61, 62, 63]
		kLeftEdge = [8, 16, 24, 32, 40, 48]
		kRightEdge = [15, 23, 31, 39, 47, 55]
		kBottomEdge = [1, 2, 3, 4, 5, 6]
		kTopEdge = [57, 58, 59, 60, 61, 62]
		
		if where not in notCenter:
			for i in range(8):
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where in kLeftEdge:
			for i in range(8):
				if i in {0, 3, 5}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where in kRightEdge:
			for i in range(8):
				if i in {2, 4, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where in kBottomEdge:
			for i in range(8):
				if i in {0, 1, 2}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where in kTopEdge:
			for i in range(8):
				if i in {5, 6, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
					
		elif where == 0:
			for i in range(8):
				if i in {0, 1, 2, 3, 5}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where == 7:
			for i in range(8):
				if i in {0, 1, 2, 4, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where == 56:
			for i in range(8):
				if i in {0, 3, 5, 6, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
		elif where == 63:
			for i in range(8):
				if i in {2, 4, 5, 6, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					if kingCheck(where, square, boardState):
						legalMoves[square] = move					
				elif colorChecker(target) != piece[0]:
					if kingCheck(where, square, boardState):
						legalMoves[square] = capture
					
	
	neatPrint64(legalMoves)
	

	moveLights = ledToSend(legalMoves)
	
	dropped = askSquare("enter piece to be placed: ")	
	if dropped != where:
		if legalMoves[dropped] != sqblack:
			boardState[dropped] = boardState[where]
			if turn == "w":
				turn = "b"
			else:
				turn = "w"
		
			lastMoved = dropped
			boardState[where] = ""
			checkerReset = ledToSend(boardLight64)
			os.system("clear")
			return lastMoved, turn
		else:
			illegalMoves[where] = capture
			illegalMoves[dropped] = move
			neatPrint64(illegalMoves)
			return lastMoved, turn
	elif dropped == where:
		return lastMoved, turn			
			
	#checkerReset = ledToSend(boardLight64)
	#neatPrint128(checkerReset)
	#os.system("clear")
	
	#neatPrint64(boardState)


			
			
	


def neatPrint64(array):
	temparray = ["  " for _ in range(64)]
	for i in range(len(array)):
		if array[i] == "":
			temparray[i] = "  "
		else:
			temparray[i] = array[i]
	
	print("8 ",temparray[56], "|",temparray[57], "|",temparray[58], "|",temparray[59], "|",temparray[60], "|",temparray[61], "|",temparray[62], "|",temparray[63])
	print("7 ",temparray[48], "|",temparray[49], "|",temparray[50], "|",temparray[51], "|",temparray[52], "|",temparray[53], "|",temparray[54], "|",temparray[55])
	print("6 ",temparray[40], "|",temparray[41], "|",temparray[42], "|",temparray[43], "|",temparray[44], "|",temparray[45], "|",temparray[46], "|",temparray[47])
	print("5 ",temparray[32], "|",temparray[33], "|",temparray[34], "|",temparray[35], "|",temparray[36], "|",temparray[37], "|",temparray[38], "|",temparray[39])
	print("4 ",temparray[24], "|",temparray[25], "|",temparray[26], "|",temparray[27], "|",temparray[28], "|",temparray[29], "|",temparray[30], "|",temparray[31])
	print("3 ",temparray[16], "|",temparray[17], "|",temparray[18], "|",temparray[19], "|",temparray[20], "|",temparray[21], "|",temparray[22], "|",temparray[23])
	print("2 ",temparray[8], "|",temparray[9], "|",temparray[10], "|",temparray[11], "|",temparray[12], "|",temparray[13], "|",temparray[14], "|",temparray[15])
	print("1 ",temparray[0], "|",temparray[1], "|",temparray[2], "|",temparray[3], "|",temparray[4], "|",temparray[5], "|",temparray[6], "|",temparray[7])
	print("   A    B    C    D    E    F    G    H")		
	
def neatPrint128(array):
	print(array[112:120])
	print(array[96:104])
	print(array[80:88])
	print(array[64:72])
	print(array[48:56])
	print(array[32:40])
	print(array[16:24])
	print(array[0:8])


	
'''	
def dangerSquares(board):
	
	boardLeftEdge = [0, 8, 16, 24, 32, 40, 48, 56]
	boardRightEdge = [7, 15, 23, 31, 39, 47, 55, 63]
	boardTopEdge = [56, 57, 58, 59, 60, 61, 62 ,63]
	boardBottomEdge = [0, 1, 2, 3, 4, 5, 6, 7]
	
	whitePieces = ["" for _ in range(64)]
	blackPieces = ["" for _ in range(64)]
	whiteKingIndex :int
	blackKingIndex :int
	
	whiteCaptureMove = [sqblack for _ in range(64)]
	blackCaptureMove = [sqblack for _ in range(64)]
	
	for i in range(64):
		if board[i] == "":
			continue
		elif colorChecker(pieceIdentify(i)) == "w":
			whitePieces[i] = board[i]
			if board[i] == "wK":
				whiteKingIndex = i
		else:
			blackPieces[i] = board[i]
			if board[i] == "bK":
				blackKingIndex = i
	
	
	for i in range(64):
		
		if board[i] == "":
			continue
		else:
			piece = pieceIdentify(i)
			#Pawn
			if piece[1] == "P":
				square = board[i]
				if piece[0] == "w":
					if square not in boardLeftEdge:
						whiteCaptureMove[i + 7] = capture
					if square not in boardRightEdge:
						whiteCaptureMove[i + 9] = capture
			
				if piece[0] == "b":
					if square not in boardLeftEdge:
						blackCaptureMove[i - 9] = capture
					if square not in boardRightEdge:
						blackCaptureMove[i - 7] = capture
			
			#Rook
			if piece[1] == "R":
				square = i
				while square not in boardTopEdge:
					square = square + 8
					if piece[0] == "w":
						whiteCaptureMove[square] = capture	
					if piece[0] == "b":
						blackCaptureMove[square] = capture			
				square = i
				while square not in boardLeftEdge:
					square -= 1
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture		
				square = i
				while square not in boardRightEdge:
					square += 1
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture		
				square = i
				while square not in boardBottomEdge:
					square = square - 8
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture		
		#Knight
			if piece[1] == "N":
				square = i
				jumps = [-17, -15, -10, -6, 6, 10, 15, 17]
		
				nLeftEdge = [17, 25, 33, 41]
				nRightEdge = [22, 30, 38, 46]
				nTopEdge = [50, 51, 52, 53]
				nBottomEdge = [10, 11, 12, 13]
		
				nBoardLeft = [16, 24, 32, 40]
				nBoardRight = [23, 31, 39, 47]
				nBoardTop = [58, 59, 60, 61]
				nBoardBottom = [2, 3, 4, 5]
		
				nBottomLeft = [0, 1, 8]
				nBottomRight = [6, 7, 15]
				nTopLeft = [48, 56, 57]
				nTopRight = [55, 62, 63]
		
				centerSquares = [18, 19, 20, 21, 26, 27, 28, 29, 34, 35, 36, 37, 42, 43, 44, 45]
		
				for n in range(len(jumps)):			
					if square in centerSquares:
						if piece[0] == "w":
							whiteCaptureMove[square + jumps[n]] = capture
						if piece[0] == "b":
							blackCaptureMove[square + jumps[n]] = capture
				
			#Center Edge Squares
					elif square in nLeftEdge:
						if n in {2, 4}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
							
					elif square in nRightEdge:
						if n in {3, 5}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
				
					elif square in nTopEdge:
						if n in {6, 7}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square in nBottomEdge:
						if n in {0, 1}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
									
			#Board Edge Squares
					elif square in nBoardLeft:
						if n in {0, 2, 4, 6}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square in nBoardRight:
						if n in {1, 3, 5, 7}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square in nBoardBottom:
						if n in {0, 1, 2, 3}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square in nBoardTop:
						if n in {4, 5, 6, 7}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
			
			
			#Center Corners
					elif square == 9:
						if n in {0, 1, 2, 4}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square == 14:
						if n in {0, 1, 3, 5}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square == 49:
						if n in {2, 4, 6, 7}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
					elif square == 54:
						if n in {3, 5, 6, 7}:
							continue
						else:
							if piece[0] == "w":
								whiteCaptureMove[square + jumps[n]] = capture
							if piece[0] == "b":
								blackCaptureMove[square + jumps[n]] = capture
			
			#Board Corners
					elif square in nBottomLeft:
						if n in {0, 1, 2, 4}:
							continue
						if n == 0:
							if n in {3, 6}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 1:
							if n in {3}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 8:
							if n in {6}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
			
					elif square in nBottomRight:
						if n in {0, 1, 3, 5}:
							continue
						if square == 7:
							if n in {2, 7}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 6:
							if n in {2}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 15:
							if n in {7}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
			
					elif square in nTopLeft:
						if n in {2, 4, 6, 7}:
							continue
						if square == 56:
							if n in {0, 5}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 48:
							if n in {0}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 57:
							if n in {5}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
					elif square in nTopRight:
						if n in {3, 5, 6, 7}:
							continue
						if square == 63:
							if n in {1, 4}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 62:
							if n in {4}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
						if square == 55:
							if n in {1}:
								continue
							else:
								if piece[0] == "w":
									whiteCaptureMove[square + jumps[n]] = capture
								if piece[0] == "b":
									blackCaptureMove[square + jumps[n]] = capture
	
		#Bishop
			if piece[1] == "B":
				bBottomRight = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 39, 47, 55, 63]
				bBottomLeft = [0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 24, 32, 40, 48, 56]
				bTopRight = [7, 15, 23, 31, 39, 47, 55, 56, 57, 58, 59, 60, 61, 62 ,63]
				bTopLeft = [0, 8, 16, 24, 32, 40, 48, 56, 57, 58, 59, 60, 61, 62 ,63]
		
				square = i
				while square not in bBottomRight:
					square = square -7
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
						
				square = i
				while square not in bBottomLeft:
					square = square -9
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
				
				square = i
				while square not in bTopRight:
					square = square +9
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
				square = i
				while square not in bTopLeft:
					square = square +7
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
	
		#Queen	
			if piece[1] == "Q":
				bBottomRight = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 39, 47, 55, 63]
				bBottomLeft = [0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 24, 32, 40, 48, 56]
				bTopRight = [7, 15, 23, 31, 39, 47, 55, 56, 57, 58, 59, 60, 61, 62 ,63]
				bTopLeft = [0, 8, 16, 24, 32, 40, 48, 56, 57, 58, 59, 60, 61, 62 ,63]
		
				square = i
				while square not in boardTopEdge:
					square = square + 8
					if piece[0] == "w":
						whiteCaptureMove[square] = capture	
					if piece[0] == "b":
						blackCaptureMove[square] = capture			
				square = i
				while square not in boardLeftEdge:
					square -= 1
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture		
				square = i
				while square not in boardRightEdge:
					square += 1
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture		
				square = i
				while square not in boardBottomEdge:
					square = square - 8
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
			
				square = i
				while square not in bBottomRight:
					square = square -7
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
						
				square = i
				while square not in bBottomLeft:
					square = square -9
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
				
				square = i
				while square not in bTopRight:
					square = square +9
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
				square = i
				while square not in bTopLeft:
					square = square +7
					if piece[0] == "w":
						whiteCaptureMove[square] = capture
					if piece[0] == "b":
						blackCaptureMove[square] = capture
					
					
		#King
			if piece[1] == "K":
				kMove = [-9, -8, -7, -1, 1, 7, 8, 9]
				notCenter = [0, 1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 23, 24, 31, 32, 39, 40, 47, 48, 55, 56, 57, 58, 59, 60, 61, 62, 63]
				kLeftEdge = [8, 16, 24, 32, 40, 48]
				kRightEdge = [15, 23, 31, 39, 47, 55]
				kBottomEdge = [1, 2, 3, 4, 5, 6]
				kTopEdge = [57, 58, 59, 60, 61, 62]
		
				if i not in notCenter:
					for k in range(8):
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i in kLeftEdge:
					for k in range(8):
						if k in {0, 3, 5}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i in kRightEdge:
					for k in range(8):
						if k in {2, 4, 7}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i in kBottomEdge:
					for k in range(8):
						if k in {0, 1, 2}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i in kTopEdge:
					for k in range(8):
						if k in {5, 6, 7}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
							
				elif i == 0:
					for k in range(8):
						if k in {0, 1, 2, 3, 5}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i == 7:
					for k in range(8):
						if k in {0, 1, 2, 4, 7}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i == 56:
					for k in range(8):
						if k in {0, 3, 5, 6, 7}:
							continue
						square = i
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
				elif i == 63:
					for k in range(8):
						if k in {2, 4, 5, 6, 7}:
							continue
						square = where
						square = square + kMove[k]
						if piece[0] == "w":
							whiteCaptureMove[square] = capture
						if piece[0] == "b":
							blackCaptureMove[square] = capture
										
							
					
	return whiteCaptureMove, blackCaptureMove

'''
	
def kingCheck(lifted, testsquare, board):
	tempState = ["" for _ in range(64)]
	legalMoves = [sqblack for _ in range(64)]
	
	for i in range(64):
		tempState[i] = board[i]
	pieceID = tempState[lifted]
	temppiece = tempState[lifted]
	tempState[testsquare] = tempState[lifted]
	tempState[lifted] = ""
	
	
	boardLeftEdge = [0, 8, 16, 24, 32, 40, 48, 56]
	boardRightEdge = [7, 15, 23, 31, 39, 47, 55, 63]
	boardTopEdge = [56, 57, 58, 59, 60, 61, 62 ,63]
	boardBottomEdge = [0, 1, 2, 3, 4, 5, 6, 7]
	
	jumps = [-17, -15, -10, -6, 6, 10, 15, 17]
				
	nLeftEdge = [17, 25, 33, 41]
	nRightEdge = [22, 30, 38, 46]
	nTopEdge = [50, 51, 52, 53]
	nBottomEdge = [10, 11, 12, 13]
	
	nBoardLeft = [16, 24, 32, 40]
	nBoardRight = [23, 31, 39, 47]
	nBoardTop = [58, 59, 60, 61]
	nBoardBottom = [2, 3, 4, 5]
	
	nBottomLeft = [0, 1, 8]
	nBottomRight = [6, 7, 15]
	nTopLeft = [48, 56, 57]
	nTopRight = [55, 62, 63]
	
	centerSquares = [18, 19, 20, 21, 26, 27, 28, 29, 34, 35, 36, 37, 42, 43, 44, 45]
	
	bBottomRight = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 39, 47, 55, 63]
	bBottomLeft = [0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 24, 32, 40, 48, 56]
	bTopRight = [7, 15, 23, 31, 39, 47, 55, 56, 57, 58, 59, 60, 61, 62 ,63]
	bTopLeft = [0, 8, 16, 24, 32, 40, 48, 56, 57, 58, 59, 60, 61, 62 ,63]
	
	kMove = [-9, -8, -7, -1, 1, 7, 8, 9]
	notCenter = [0, 1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 23, 24, 31, 32, 39, 40, 47, 48, 55, 56, 57, 58, 59, 60, 61, 62, 63]
	kLeftEdge = [8, 16, 24, 32, 40, 48]
	kRightEdge = [15, 23, 31, 39, 47, 55]
	kBottomEdge = [1, 2, 3, 4, 5, 6]
	kTopEdge = [57, 58, 59, 60, 61, 62]
	
	for where in range(64):

		
	
		piece = tempState[testsquare]

		enemy = testpieceIdentify(where, tempState)
		
		if tempState[where] == "":
			continue
		elif colorChecker(tempState[testsquare]) != colorChecker(enemy):
			piece = testpieceIdentify(where, tempState)
			#Pawn
			if piece[1] == "P":
				if piece[0] == "w" and where not in boardTopEdge:
					if testpieceIdentify(where + 8, tempState) == "":
						legalMoves[where + 8] = move
						if 7 < where < 17 :
							if testpieceIdentify(where + 16, tempState) == "":
								legalMoves[where + 16] = move
					if where not in boardLeftEdge:
						if testpieceIdentify(where + 7, tempState) != "":
							if colorChecker(testpieceIdentify(where + 7, tempState)) == "b":
								legalMoves[where + 7] = capture
					if where not in boardRightEdge:
						if testpieceIdentify(where + 9,tempState) != "":
							if colorChecker(testpieceIdentify(where + 9, tempState)) == "b":
								legalMoves[where + 9] = capture					
			
			#Black Pawn		
				if piece[0] == "b" and where not in boardBottomEdge:
					if testpieceIdentify(where - 8, tempState) == "":
						legalMoves[where - 8] = move
						if 47 < where < 56 :
							if testpieceIdentify(where - 16, tempState) == "":
								legalMoves[where - 16] = move
					if where not in boardLeftEdge:
						if testpieceIdentify(where - 9, tempState) != "":
							if colorChecker(testpieceIdentify(where - 9, tempState)) == "w":
								legalMoves[where - 9] = capture
					if where not in boardRightEdge:
						if testpieceIdentify(where - 7, tempState) != "":
							if colorChecker(testpieceIdentify(where - 7, tempState)) == "w":
								legalMoves[where - 7] = capture	
			
			#Rook
			if piece[1] == "R":
				#UP ---------------------------------------------
				square = where
				while square not in boardTopEdge:
					square = square + 8
					target = testpieceIdentify(square,tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				
				#LEFT
				square = where
				while square not in boardLeftEdge:
					square -= 1
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break

				#RIGHT
				square = where
				while square not in boardRightEdge:
					square += 1
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
					
				#DOWN
				square = where
				while square not in boardBottomEdge:
					square = square - 8
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
			
			#Knight
			if piece[1] == "N":
				square = where
				
				
				for i in range(len(jumps)):			
					if square in centerSquares:
						if testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					
					#Center Edge Squares
					elif square in nLeftEdge:
						if i in {2, 4}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square in nRightEdge:
						if i in {3, 5}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square in nTopEdge:
						if i in {6, 7}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square in nBottomEdge:
						if i in {0, 1}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
											
					#Board Edge Squares
					elif square in nBoardLeft:
						if i in {0, 2, 4, 6}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square in nBoardRight:
						if i in {1, 3, 5, 7}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square in nBoardBottom:
						if i in {0, 1, 2, 3}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square in nBoardTop:
						if i in {4, 5, 6, 7}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					
					
					#Center Corners
					elif square == 9:
						if i in {0, 1, 2, 4}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square == 14:
						if i in {0, 1, 3, 5}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square == 49:
						if i in {2, 4, 6, 7}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					elif square == 54:
						if i in {3, 5, 6, 7}:
							continue
						elif testpieceIdentify(square + jumps[i], tempState) == "":
							legalMoves[square + jumps[i]] = move
						elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
							legalMoves[square + jumps[i]] = capture
					
					#Board Corners
					elif square in nBottomLeft:
						if i in {0, 1, 2, 4}:
							continue
						if square == 0:
							if i in {3, 6}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 1:
							if i in {3}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 8:
							if i in {6}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
					
					elif square in nBottomRight:
						if i in {0, 1, 3, 5}:
							continue
						if square == 7:
							if i in {2, 7}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 6:
							if i in {2}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 15:
							if i in {7}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
					
					elif square in nTopLeft:
						if i in {2, 4, 6, 7}:
							continue
						if square == 56:
							if i in {0, 5}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 48:
							if i in {0}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 57:
							if i in {5}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
					elif square in nTopRight:
						if i in {3, 5, 6, 7}:
							continue
						if square == 63:
							if i in {1, 4}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 62:
							if i in {4}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
						if square == 55:
							if i in {1}:
								continue
							elif testpieceIdentify(square + jumps[i], tempState) == "":
								legalMoves[square + jumps[i]] = move
							elif colorChecker(testpieceIdentify(square + jumps[i], tempState)) != piece[0]:
								legalMoves[square + jumps[i]] = capture
										
			#Bishop
			if piece[1] == "B":
				
				
				square = where
				while square not in bBottomRight:
					square = square -7
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break	
				square = where
				while square not in bBottomLeft:
					square = square -9
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				square = where
				while square not in bTopRight:
					square = square +9
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				square = where
				while square not in bTopLeft:
					square = square +7
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				
			#Queen
			if piece[1] == "Q":
			
				#Diagonal Bottom Right
				square = where
				while square not in bBottomRight:
					square = square -7
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break	
				square = where
				while square not in bBottomLeft:
					square = square -9
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				square = where
				while square not in bTopRight:
					square = square +9
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				square = where
				while square not in bTopLeft:
					square = square +7
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				
				#UP ---------------------------------------------
				square = where
				while square not in boardTopEdge:
					square = square + 8
					target = testpieceIdentify(square,tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
				
				#LEFT
				square = where
				while square not in boardLeftEdge:
					square -= 1
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break

				#RIGHT
				square = where
				while square not in boardRightEdge:
					square += 1
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
					
				#DOWN
				square = where
				while square not in boardBottomEdge:
					square = square - 8
					target = testpieceIdentify(square, tempState)
					if target == "":
						legalMoves[square] = move
						continue
					if colorChecker(target) != piece[0]:
						legalMoves[square] = capture
					break
			
			#King
			if piece[1] == "K":
				
				
				if where not in notCenter:
					for i in range(8):
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where in kLeftEdge:
					for i in range(8):
						if i in {0, 3, 5}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where in kRightEdge:
					for i in range(8):
						if i in {2, 4, 7}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where in kBottomEdge:
					for i in range(8):
						if i in {0, 1, 2}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where in kTopEdge:
					for i in range(8):
						if i in {5, 6, 7}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
							
				elif where == 0:
					for i in range(8):
						if i in {0, 1, 2, 3, 5}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where == 7:
					for i in range(8):
						if i in {0, 1, 2, 4, 7}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where == 56:
					for i in range(8):
						if i in {0, 3, 5, 6, 7}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture
				elif where == 63:
					for i in range(8):
						if i in {2, 4, 5, 6, 7}:
							continue
						square = where
						square = square + kMove[i]
						target = testpieceIdentify(square, tempState)
						if target == "":
							legalMoves[square] = move					
						elif colorChecker(target) != piece[0]:
							legalMoves[square] = capture

	whiteKing = kingLocation("wK", tempState)
	blackKing = kingLocation("bK", tempState)
	
	if colorChecker(pieceID) == "w":
		if legalMoves[whiteKing] == capture:
			return False
		else:
			return True
	elif colorChecker(pieceID) == "b":
		if legalMoves[blackKing] == capture:
			return False
		else:
			return True
		
	
	
	
	
	


		
neatPrint64(boardState)	
toGO = white
		
while True:
	#print(gameturn)
	#whiteAttack, blackAttack = dangerSquares(boardState)
	#neatPrint64(whiteAttack)
	#neatPrint64(blackAttack)
	#whiteKing = kingLocation("wK")
	#blackKing = kingLocation("bK")
	'''
	if whiteAttack[blackKing] == capture:
		#asdfs
		a=1
	'''
	
	if gameturn == "w":
		toGO = "White"
	elif gameturn == "b":
		toGO = "Black"
	lifted = askSquare(toGO+ " to go ")
	while pieceIdentify(lifted) == "":
		print("There is no piece on that square. Pick a square with a piece.")
		lifted = askSquare("enter piece to be lifted: ")
	color = pieceIdentify(lifted)	
	if color[0] == gameturn:
		
		lastMoved, gameturn = liftedLegalMoves(lifted, gameturn, lastMoved)
		neatPrint64(boardState)
		
		indexToAlg(lastMoved)
			

