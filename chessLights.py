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
	pieceLocation[63] = "wK"
	pieceLocation[28] = "bB"
	
	#pieceLocation[63] = "bR"
	#pieceLocation[62] = "bN"
	#pieceLocation[61] = "bB"
	#pieceLocation[60] = "bK"
	#pieceLocation[59] = "bQ"
	#pieceLocation[58] = "bB"
	#pieceLocation[57] = "bN"
	#pieceLocation[56] = "bR"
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


def askSquare(prompt):
	while True:
		answer = input(prompt).strip()
		try:
			square = int(answer)
		except ValueError:
			print("Please enter a whole number from 0 to 63.")
			continue
		if 0 <= square <= 63:
			return square
		print("That square is off the board. Please enter 0 to 63.")



#Fuck
def liftedLegalMoves(where):
	legalMoves = [sqblack for _ in range(64)]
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
		if piece[0] == "b" and where not in boardBottomEdge:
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
	
	#Rook
	if piece[1] == "R":
		#UP ---------------------------------------------
		square = where
		while square not in boardTopEdge:
			square = square + 8
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		
		#LEFT
		square = where
		while square not in boardLeftEdge:
			square -= 1
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break

		#RIGHT
		square = where
		while square not in boardRightEdge:
			square += 1
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
			
		#DOWN
		square = where
		while square not in boardBottomEdge:
			square = square - 8
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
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
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			
			#Center Edge Squares
			elif square in nLeftEdge:
				if i in {2, 4}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square in nRightEdge:
				if i in {3, 5}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square in nTopEdge:
				if i in {6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square in nBottomEdge:
				if i in {0, 1}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
									
			#Board Edge Squares
			elif square in nBoardLeft:
				if i in {0, 2, 4, 6}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square in nBoardRight:
				if i in {1, 3, 5, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square in nBoardBottom:
				if i in {0, 1, 2, 3}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square in nBoardTop:
				if i in {4, 5, 6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			
			
			#Center Corners
			elif square == 9:
				if i in {0, 1, 2, 4}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square == 14:
				if i in {0, 1, 3, 5}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square == 49:
				if i in {2, 4, 6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			elif square == 54:
				if i in {3, 5, 6, 7}:
					continue
				elif pieceIdentify(square + jumps[i]) == "":
					legalMoves[square + jumps[i]] = move
				elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
					legalMoves[square + jumps[i]] = capture
			
			#Board Corners
			elif square in nBottomLeft:
				if i in {0, 1, 2, 4}:
					continue
				if square == 0:
					if i in {3, 6}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 1:
					if i in {3}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 8:
					if i in {6}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
			
			elif square in nBottomRight:
				if i in {0, 1, 3, 5}:
					continue
				if square == 7:
					if i in {2, 7}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 6:
					if i in {2}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 15:
					if i in {7}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
			
			elif square in nTopLeft:
				if i in {2, 4, 6, 7}:
					continue
				if square == 56:
					if i in {0, 5}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 48:
					if i in {0}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 57:
					if i in {5}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
			elif square in nTopRight:
				if i in {3, 5, 6, 7}:
					continue
				if square == 63:
					if i in {1, 4}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 62:
					if i in {4}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
						legalMoves[square + jumps[i]] = capture
				if square == 55:
					if i in {1}:
						continue
					elif pieceIdentify(square + jumps[i]) == "":
						legalMoves[square + jumps[i]] = move
					elif colorChecker(pieceIdentify(square +jumps[i])) != piece[1]:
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
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break	
		square = where
		while square not in bBottomLeft:
			square = square -9
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		square = where
		while square not in bTopRight:
			square = square +9
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		square = where
		while square not in bTopLeft:
			square = square +7
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		
	#Queen
	if piece[1] == "Q":
		bBottomRight = [0, 1, 2, 3, 4, 5, 6, 7, 15, 23, 31, 39, 47, 55, 63]
		bBottomLeft = [0, 1, 2, 3, 4, 5, 6, 7, 8, 16, 24, 32, 40, 48, 56]
		bTopRight = [7, 15, 23, 31, 39, 47, 55, 56, 57, 58, 59, 60, 61, 62 ,63]
		bTopLeft = [0, 8, 16, 24, 32, 40, 48, 56, 57, 58, 59, 60, 61, 62 ,63]
		
		#Diagonal Bottom Right
		square = where
		while square not in bBottomRight:
			square = square -7
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break	
		
		#Diagonal Bottom Left
		square = where
		while square not in bBottomLeft:
			square = square -9
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		square = where
		
		#Diagonal Top Right
		while square not in bTopRight:
			square = square +9
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		square = where
		
		#Diagonal Top Left
		while square not in bTopLeft:
			square = square +7
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		
		#UP 
		square = where
		while square not in boardTopEdge:
			square = square + 8
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
		
		#LEFT
		square = where
		while square not in boardLeftEdge:
			square -= 1
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break

		#RIGHT
		square = where
		while square not in boardRightEdge:
			square += 1
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
				legalMoves[square] = capture
			break
			
		#DOWN
		square = where
		while square not in boardBottomEdge:
			square = square - 8
			target = pieceIdentify(square)
			if target == "":
				legalMoves[square] = move
				continue
			if colorChecker(target) != piece[1]:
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
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where in kLeftEdge:
			for i in range(8):
				if i in {0, 3, 5}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where in kRightEdge:
			for i in range(8):
				if i in {2, 4, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where in kBottomEdge:
			for i in range(8):
				if i in {0, 1, 2}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where in kTopEdge:
			for i in range(8):
				if i in {5, 6, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
					
		elif where == 0:
			for i in range(8):
				if i in {0, 1, 2, 3, 5}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where == 7:
			for i in range(8):
				if i in {0, 1, 2, 4, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where == 56:
			for i in range(8):
				if i in {0, 3, 5, 6, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
		elif where == 63:
			for i in range(8):
				if i in {2, 4, 5, 6, 7}:
					continue
				square = where
				square = square + kMove[i]
				target = pieceIdentify(square)
				if target == "":
					legalMoves[square] = move					
				elif colorChecker(target) != piece[1]:
					legalMoves[square] = capture
					
	
	
	moveLights = ledToSend(legalMoves)
	neatPrint128(moveLights)
	
	dropped = askSquare("enter piece to be placed: ")
	boardState[dropped] = boardState[where]
	if dropped != where:
		lastMoved = where
		boardState[where] = ""
	checkerReset = ledToSend(boardLight64)
	neatPrint128(checkerReset)
	neatPrint64(boardState)
	


def neatPrint64(array):
	print(array[56:64])
	print(array[48:56])
	print(array[40:48])
	print(array[32:40])
	print(array[24:32])
	print(array[16:24])
	print(array[8:16])
	print(array[0:8])		
	
def neatPrint128(array):
	print(array[112:120])
	print(array[96:104])
	print(array[80:88])
	print(array[64:72])
	print(array[48:56])
	print(array[32:40])
	print(array[16:24])
	print(array[0:8])
		
	
neatPrint64(boardState)			


lifted = askSquare("enter piece to be lifted: ")
while pieceIdentify(lifted) == "":
	print("There is no piece on that square. Pick a square with a piece.")
	lifted = askSquare("enter piece to be lifted: ")
liftedLegalMoves(lifted)

#re-wrote the conversion of the 64 array to the future 128 wired led strip
#testarray64 = [i for i in range(64)]
#print(testarray64)
#testarray128 = ledToSend(testarray64)
#print(testarray128)				
print("the last moved piece was ", lastMoved)		
