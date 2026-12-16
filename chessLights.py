from array import array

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
	alg :int = 0
	
	if square[0] == "b":
		alg = 1
	elif square[0] == "c":
		alg = 2
	elif square[0] == "d":
		alg = 3
	elif square[0] == "e":
		alg = 4
	elif square[0] == "f":
		alg = 5
	elif square[0] == "g":
		alg = 6
	elif square[0] == "h":
		alg = 7
	else:
		alg = 0
	
	index :int= int(square[1]) - 1
	index = index * 8 + alg
	return index

# Standard starting position of the chess pieces	
def defaultBoard():
	pieceLocation = ["" for _ in range(64)]
	#pieceLocation[0] = "wR"
	#pieceLocation[1] = "wN"
	#pieceLocation[2] = "wB"
	#pieceLocation[3] = "wQ"
	#pieceLocation[4] = "wK"
	#pieceLocation[5] = "wB"
	#pieceLocation[6] = "wN"
	#pieceLocation[7] = "wR"
	#pieceLocation[8] = "wP"
	#pieceLocation[9] = "wP"
	#pieceLocation[10] = "wP"
	#pieceLocation[11] = "wP"
	#pieceLocation[12] = "wP"
	#pieceLocation[13] = "wP"
	#pieceLocation[14] = "wP"
	#pieceLocation[15] = "wP"
	
	#Test Pieces
	pieceLocation[40] = "wR"
	#pieceLocation[31] = "bP"
	
	#pieceLocation[63] = "bR"
	#pieceLocation[62] = "bN"
	#pieceLocation[61] = "bB"
	#pieceLocation[60] = "bK"
	#pieceLocation[59] = "bQ"
	#pieceLocation[58] = "bB"
	#pieceLocation[57] = "bN"
	pieceLocation[56] = "bR"
	#pieceLocation[55] = "bP"
	#pieceLocation[54] = "bP"
	#pieceLocation[53] = "bP"
	#pieceLocation[52] = "bP"
	#pieceLocation[51] = "bP"
	#pieceLocation[50] = "bP"
	#pieceLocation[49] = "bP"
	#pieceLocation[48] = "bP"
	
	return pieceLocation

# Initializing the board lighting. Probably would be easier as a single function	
boardLight64 = lightCheckerBoard64()
boardLight128 = ledToSend(boardLight64)

boardState = defaultBoard()

#Just in case it is needed
def kingLocation(piece):
	place :int
	
	for i in range(len(boardState)):
		if boardState[i] == piece:
			place = i
			return place

whiteKing = kingLocation("wK")
blackKind = kingLocation("bK")

# Recorded as an index		
lastMoved :int = 0

# What am I even doing here?
def pieceIdentify(index):
	pieceLocality = boardState[index]
	return pieceLocality

def colorChecker(name):
	pieceCharacter = name[0]
	return pieceCharacter

#Fuck
def liftedLegalMoves(where):
	legalMoves = [sqblack for _ in range(64)]
	piece = pieceIdentify(where)
	legalMoves[where] = lift
	boardLeftEdge = [0, 8, 16, 24, 32, 40, 48, 56]
	boardRightEdge = [7, 15, 23, 31, 39, 47, 55, 63]
	boardTopEdge = [56, 57, 58, 59, 60, 61, 62 ,63]
	boardBottomEdge = [0, 1, 2, 3, 4, 5, 6, 7]
	
	#White Pawn
	if piece[1] == "P":
		if piece[0] == "w":
			if pieceIdentify(where + 8) == "":
				legalMoves[where + 8] = move
				if 7 < where < 17 :
					if pieceIdentify(where + 16) == "":
						legalMoves[where + 16] = move
			if where not in boardLeftEdge:
				if pieceIdentify(where + 7) != "":
					if colorChecker(pieceIdentify(where + 7)) == "b":
						legalMoves[where + 7] = capture
			if where not in boardRightEdge:
				if pieceIdentify(where + 9) != "":
					if colorChecker(pieceIdentify(where + 9)) == "b":
						legalMoves[where + 9] = capture						
	
	#Black Pawn
		if piece[0] == "b":
			if pieceIdentify(where - 8) == "":
				legalMoves[where - 8] = move
				if 47 < where < 56 :
					if pieceIdentify(where - 16) == "":
						legalMoves[where - 16] = move
			if where not in boardLeftEdge:
				if pieceIdentify(where - 9) != "":
					if colorChecker(pieceIdentify(where - 9)) == "w":
						legalMoves[where - 9] = capture
			if where not in boardRightEdge:
				if pieceIdentify(where - 7) != "":
					if colorChecker(pieceIdentify(where - 7)) == "w":
						legalMoves[where - 7] = capture	
	
	#white Rook
	if piece[1] == "R":
		upCounter :int= 0
		leftCounter = 0
		rightCounter = 0
		downCounter = 0

		if piece[0] == "w":
			#UP ---------------------------------------------
			if where not in boardTopEdge:
				for upCounter in range(8):
					if pieceIdentify((upCounter + 1)*8 + where) != "":
						if colorChecker(pieceIdentify((upCounter + 1)*8 + where)) == "b":
							legalMoves[(upCounter + 1)*8 + where] = capture
							break
						else:
							break
					else:
						legalMoves[(upCounter + 1)*8 + where] = move
						if ((upCounter + 1)*8 + where) in boardTopEdge:
							break

			#LEFT
			if where not in boardLeftEdge:
				if pieceIdentify(where + 7) != "":
					if colorChecker(pieceIdentify(where + 7)) == "b":
						legalMoves[where + 7] = capture
			#RIGHT
			if where not in boardRightEdge:
				if pieceIdentify(where + 9) != "":
					if colorChecker(pieceIdentify(where + 9)) == "b":
						legalMoves[where + 9] = capture
			#DOWN
	#White Knight
	
	#White Bishop
	
	#White Queen
	
	#white King
	
	moveLights = ledToSend(legalMoves)
	print(moveLights)
	dropped = int(input("enter piece to be placed: "))
	boardState[dropped] = boardState[where]
	if where != dropped:
		boardState[where] = ""
	checkerReset = ledToSend(boardLight64)
	print(checkerReset)
	print(boardState)
	
	
	
print(boardState)			
lifted = int(input("enter piece to be lifted: "))
liftedLegalMoves(lifted)

#re-wrote the conversion of the 64 array to the future 128 wired led strip
#testarray64 = [i for i in range(64)]
#print(testarray64)
#testarray128 = ledToSend(testarray64)
#print(testarray128)				
		
