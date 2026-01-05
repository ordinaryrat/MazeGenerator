# 10/3/2025, OrdinaryRat

from random import randint, choice
from math import floor, log

class Maze:
    def __init__(self, mazeWidth=50, mazeHeight=50):
        self.tiles = []
        self.startPosition = 0
        self.endPosition = 0
        self.mazeWidth = mazeWidth
        self.mazeHeight = mazeHeight
        self.solution = [] #Used for training
    
    def __str__(self):
        outputString = ""
        for index, tile in enumerate(self.tiles):
            outputString += ["⬛", "  ", "🔴", "🟪", "🔴"][tile]
            if (index + 1) % self.mazeWidth == 0:
                outputString += "\n"
        return outputString
    
    def generate_maze(self, straightness=3, splitPaths=5, maxSizeProportion=0.8):
        '''
            straightness --> Reduces likelihood of rotating current draw direction. So higher means more long straight lines while lower has the opposite effect.
            splitPaths --> Effects the number of diverging paths from the solution that are generated. Higher will increase the amount, although not directly proportional due to path attempts not always working out.
            maxSizeProportion --> How long should lines be at max in comparision to the mapWidth and mapHeight
        '''
        
        # Top row is counted first (left to right)
        mazeWidth = self.mazeWidth # So I don't have to write self here
        mazeHeight = self.mazeHeight
        
        self.tiles = []
        for _ in range(mazeHeight * mazeWidth):
            self.tiles.append(0)
        
        self.startPosition = randint(0, (mazeWidth * mazeHeight) - 1)
        positions = [self.startPosition]
        
        solutionMoves = []
        while len(positions) < int((mazeWidth * mazeHeight)**(maxSizeProportion)):
            possibleMovements = []
            if positions[-1] % mazeWidth > 0:
                possibleMovements.append(-1)
            if mazeWidth - (positions[-1] % mazeWidth) != 1:
                possibleMovements.append(1)
            if floor(positions[-1]/mazeWidth) < mazeHeight - 1:
                possibleMovements.append(mazeHeight)
            if floor(positions[-1]/mazeWidth) != 0:
                possibleMovements.append(-mazeHeight)
                
            possMoveIndex = 0
            while possMoveIndex < len(possibleMovements):
                if positions[-1] + possibleMovements[possMoveIndex] in positions or ((positions[-1] + possibleMovements[possMoveIndex] + 1 in positions) + (positions[-1] + possibleMovements[possMoveIndex] - 1 in positions) + (positions[-1] + possibleMovements[possMoveIndex] + mazeWidth in positions) + (positions[-1] + possibleMovements[possMoveIndex] - mazeHeight in positions)) >= 2:
                    possibleMovements.pop(possMoveIndex)
                else:
                    possMoveIndex += 1
            
            if len(possibleMovements) == 0:
                break
                
            
            touchings = []
            for possMove in possibleMovements:
                touchings.append(0)
                for x in range(7):
                    x -= 3
                    for y in range(7):
                        y -= 3
                        newPos = (positions[-1] + possMove + (mazeWidth * x) + y)
                        if floor(newPos/mazeWidth) > mazeHeight - 1:
                            touchings[-1] += 1
                        elif floor(newPos/mazeWidth) < 0:
                            touchings[-1] += 1
                        elif mazeWidth - (newPos % mazeWidth) == 1:
                            touchings[-1] += 1
                        elif newPos % mazeWidth == 0:
                            touchings[-1] += 1
                        else:
                            touchings[-1] += (positions[-1] + possMove + (mazeWidth * x) + y) in positions

            chanceList = []
            for index, possMove in enumerate(possibleMovements):
                for _ in range(int((1 + max(touchings) - touchings[index])**straightness)):
                    chanceList.append(possMove)
            
            solutionMoves.append(choice(chanceList))
            positions.append(positions[-1] + solutionMoves[-1])
            if solutionMoves[-1] == 1:
                solutionMoves[-1] = "r"
            elif solutionMoves[-1] == -1:
                solutionMoves[-1] = "l"
            elif solutionMoves[-1] == mazeWidth:
                solutionMoves[-1] = "d"
            elif solutionMoves[-1] == -mazeWidth:
                solutionMoves[-1] = "u"
            
            
        self.startPosition = positions[0]    
        self.endPosition = positions[-1]   

        
        self.solution = solutionMoves
        
        #Next need to go on to random points that are uncovered and apply same thing, but don't add start and end.
        totalSplitPathsAttempts = (splitPaths**3) * (min(mazeWidth, mazeHeight)**0.5)
        splitPathsAttempts = totalSplitPathsAttempts
        while splitPathsAttempts > 0:
            if splitPathsAttempts % 100 == 0:
                print(f"{splitPathsAttempts}/{totalSplitPathsAttempts}")
            splitStartingPoint = choice(range(mazeWidth * mazeHeight))
            if self.tiles[splitStartingPoint] == 0 and ((splitStartingPoint + 1 in positions) + (splitStartingPoint - 1 in positions) + (splitStartingPoint + mazeWidth in positions) + (splitStartingPoint - mazeHeight in positions)) == 1:
                positions.append(splitStartingPoint)
                lengthOfSplit = 0
                while lengthOfSplit < int((mazeWidth * mazeHeight)**(maxSizeProportion)):
                    possibleMovements = []
                    if positions[-1] % mazeWidth > 0:
                        possibleMovements.append(-1)
                    if mazeWidth - (positions[-1] % mazeWidth) != 1:
                        possibleMovements.append(1)
                    if floor(positions[-1]/mazeWidth) < mazeHeight - 1:
                        possibleMovements.append(mazeHeight)
                    if floor(positions[-1]/mazeWidth) != 0:
                        possibleMovements.append(-mazeHeight)
                        
                    possMoveIndex = 0
                    while possMoveIndex < len(possibleMovements):
                        if positions[-1] + possibleMovements[possMoveIndex] in positions or ((positions[-1] + possibleMovements[possMoveIndex] + 1 in positions) + (positions[-1] + possibleMovements[possMoveIndex] - 1 in positions) + (positions[-1] + possibleMovements[possMoveIndex] + mazeWidth in positions) + (positions[-1] + possibleMovements[possMoveIndex] - mazeHeight in positions)) >= 2:
                            possibleMovements.pop(possMoveIndex)
                        else:
                            possMoveIndex += 1
                    
                    if len(possibleMovements) == 0:
                        break
                        
                    touchings = []
                    for possMove in possibleMovements:
                        touchings.append(0)
                        for x in range(7):
                            x -= 3
                            for y in range(7):
                                y -= 3
                                newPos = (positions[-1] + possMove + (mazeWidth * x) + y)
                                if floor(newPos/mazeWidth) > mazeHeight - 1:
                                    touchings[-1] += 1
                                elif floor(newPos/mazeWidth) < 0:
                                    touchings[-1] += 1
                                elif mazeWidth - (newPos % mazeWidth) == 1:
                                    touchings[-1] += 1
                                elif newPos % mazeWidth == 0:
                                    touchings[-1] += 1
                                else:
                                    touchings[-1] += (positions[-1] + possMove + (mazeWidth * x) + y) in positions

                    chanceList = []
                    for index, possMove in enumerate(possibleMovements):
                        for _ in range(int((1 + max(touchings) - touchings[index])**straightness)):
                            chanceList.append(possMove)
                            
                    positions.append(positions[-1] + choice(chanceList))
                    lengthOfSplit += 1
            
            splitPathsAttempts -= 1
        
        for position in positions:
            self.tiles[position] = 1
            
        #Should be done last
        self.tiles[self.startPosition] = 2
        self.tiles[self.endPosition] = 3