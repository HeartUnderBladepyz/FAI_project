# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState


class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood().asList()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]


        "*** YOUR CODE HERE ***"
        curFood = currentGameState.getFood().asList()
        all_distance = []

        newGhostPos = successorGameState.getGhostPositions()
        for ghost_pos in newGhostPos:
            distance_ghost = util.manhattanDistance(newPos, ghost_pos)
            for current_food in curFood:
                distance_food = -util.manhattanDistance(newPos, current_food)
                if distance_ghost <= 1: # avoid close distance with the ghost
                    distance  = float('-inf')
                else:
                    distance = distance_food    # if ghost far away, just eat the closest food 
                 
                all_distance.append(distance)

        return max(all_distance) 

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        def minimax_value(state, agent_index, depth):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            
            actions = state.getLegalActions(agent_index)
            all_values = []
            num_agents = state.getNumAgents()
            next_agent = (agent_index + 1) % num_agents
            next_depth = depth + 1

            for action in actions:
                successor = state.generateSuccessor(agent_index, action)
                if agent_index == num_agents - 1:
                    child_value = minimax_value(successor, next_agent, next_depth)
                else:
                    child_value = minimax_value(successor, next_agent, depth)
                all_values.append(child_value)

            if agent_index == 0:
                return max(all_values)
            else:
                return min(all_values)
            
        best_score = float('-inf')
        best_action = None
        actions = gameState.getLegalActions(0)

        for action in actions:
            successor = gameState.generateSuccessor(0, action)
            score = minimax_value(successor, agent_index=1, depth=0)
            if score > best_score:
                best_score = score
                best_action = action

        return best_action

        # util.raiseNotDefined()

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        def value(state, agent_index, depth, alpha, beta):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
        
            if agent_index == 0:
                return max_value(state, depth, alpha, beta)
            else:
                return min_value(state, agent_index, depth, alpha, beta)


        def max_value(state, depth, alpha, beta):
            v = float('-inf')
            actions = state.getLegalActions(0)

            for action in actions:
                successor = state.generateSuccessor(0, action)
                child = value(successor, 1, depth, alpha, beta)
                v = max(v, child)
                if v > beta:
                    return v
                alpha = max(alpha, v)

            return v
        

        def min_value(state, agent_index, depth, alpha, beta):
            v = float('inf')
            actions = state.getLegalActions(agent_index)
            num_agents = state.getNumAgents()
            next_agent = agent_index + 1
            next_depth = depth + 1

            for action in actions:
                successor = state.generateSuccessor(agent_index, action)
                if agent_index == num_agents - 1:
                    child = value(successor, 0, next_depth, alpha, beta)
                else:
                    child = value(successor, next_agent, depth, alpha, beta)
                v = min(v, child)
                if v < alpha:
                    return v
                beta = min(beta, v)

            return v
        

        best_score = float('-inf')
        alpha = float('-inf')
        beta = float('inf')
        best_action = None
        actions = gameState.getLegalActions(0)

        for action in actions:
            successor = gameState.generateSuccessor(0, action)
            score = value(successor, agent_index=1, depth=0, alpha=alpha, beta=beta)
            if score > best_score:
                best_score = score
                best_action = action
            alpha = max(alpha, best_score)

        return best_action

        # util.raiseNotDefined()

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        def value(state, agent_index, depth):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
        
            if agent_index == 0:
                return max_value(state, depth)
            else:
                return exp_value(state, agent_index, depth)


        def max_value(state, depth):
            v = float('-inf')
            actions = state.getLegalActions(0)

            for action in actions:
                successor = state.generateSuccessor(0, action)
                child = value(successor, 1, depth)
                v = max(v, child)

            return v
        

        def exp_value(state, agent_index, depth):
            v = 0
            actions = state.getLegalActions(agent_index)
            num_agents = state.getNumAgents()
            next_agent = agent_index + 1
            next_depth = depth + 1
            p = 1 / len(actions) 

            for action in actions:
                successor = state.generateSuccessor(agent_index, action)
                if agent_index == num_agents - 1:
                    child = value(successor, 0, next_depth)
                else:
                    child = value(successor, next_agent, depth)
                v += p * child

            return v
        

        best_score = float('-inf')
        best_action = None
        actions = gameState.getLegalActions(0)

        for action in actions:
            successor = gameState.generateSuccessor(0, action)
            score = value(successor, agent_index=1, depth=0)
            if score > best_score:
                best_score = score
                best_action = action

        return best_action
        # util.raiseNotDefined()

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <
    use game score as the base score; 
    use food_score to encourage eating food;
    use capsule_score to encourage eating capsules;
    use ghost_score to encourage eating scared ghosts and avoid close distance with normal ghosts;
    final score is the sum of abovementioned scores
    >
    """
    "*** YOUR CODE HERE ***"
    if currentGameState.isWin():
        return 1e12
    elif currentGameState.isLose():
        return -1e12

    PacmanPos = currentGameState.getPacmanPosition()
    FoodPos = currentGameState.getFood().asList()
    CapsulesPos = currentGameState.getCapsules()
    GhostStates = currentGameState.getGhostStates()

    distance_food = [util.manhattanDistance(PacmanPos, food) for food in FoodPos]
    food_score = -min(distance_food)

    if len(CapsulesPos) == 0:
        capsule_score = 0
    else:
        distance_capsule = [util.manhattanDistance(PacmanPos, capsule) for capsule in CapsulesPos]
        capsule_score = -min(distance_capsule)

    ghost_states = {util.manhattanDistance(PacmanPos, Ghost.getPosition()): Ghost.scaredTimer for Ghost in GhostStates}
    min_ghost_distance = min(ghost_states)
    scared_time = ghost_states[min_ghost_distance]

    if scared_time > min_ghost_distance:
        ghost_score = 1e3 if min_ghost_distance <= 2 else -min_ghost_distance
    else:
        ghost_score = -1e3 if min_ghost_distance <= 1 else min_ghost_distance

    scores = (
        food_score
        + capsule_score
        + ghost_score
        + currentGameState.getScore() 
    )

    return scores
    # util.raiseNotDefined()

# Abbreviation
better = betterEvaluationFunction
