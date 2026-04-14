# search.py
# ---------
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


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from util import Stack, Queue, PriorityQueue
from typing import List

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    start_node = problem.getStartState()

    path = []
    closed_states = set()
    frontier = Stack()  # DFS
    frontier.push((start_node, path)) # initial state and path

    while not frontier.isEmpty():
        next_state, path = frontier.pop()

        if problem.isGoalState(next_state):
            return path
        
        if next_state not in closed_states:
            closed_states.add(next_state)
        
            for child_state in problem.getSuccessors(next_state):
                frontier.push(
                    (
                        child_state[0], 
                        path + [child_state[1]]
                    )
                )

    print('Error: Goal state not found')
    return []
    # util.raiseNotDefined()

def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    start_node = problem.getStartState()

    path = []
    closed_states = set()
    frontier = Queue()  # BFS
    frontier.push((start_node, path)) # initial state and path

    while not frontier.isEmpty():
        next_state, path = frontier.pop()

        if problem.isGoalState(next_state):
            return path
        
        if next_state not in closed_states:
            closed_states.add(next_state)
        
            for child_state in problem.getSuccessors(next_state):
                frontier.push(
                    (
                        child_state[0], 
                        path + [child_state[1]]
                    )
                )

    print('Error: Goal state not found')
    return []
    # util.raiseNotDefined()

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    start_node = problem.getStartState()

    path = []
    closed_states = set()
    frontier = PriorityQueue()  # UCS
    frontier.push((start_node, path), 0) # initial state, path and priority

    while not frontier.isEmpty():
        next_state, path = frontier.pop()

        if problem.isGoalState(next_state):
            return path
        
        if next_state not in closed_states:
            closed_states.add(next_state)
        
            for child_state in problem.getSuccessors(next_state):
                frontier.push(
                    (
                        child_state[0], 
                        path + [child_state[1]]
                    ), 
                    problem.getCostOfActions(path + [child_state[1]])
                )

    print('Error: Goal state not found')
    return []
    # util.raiseNotDefined()

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    start_node = problem.getStartState()

    path = []
    closed_cost = {start_node: 0}
    frontier = PriorityQueue()  
    frontier.push(
        (start_node, path), 
        0 + heuristic(start_node, problem)   # initial state, path and priority
    ) 

    while not frontier.isEmpty():
        next_state, path = frontier.pop()
        current_cost = problem.getCostOfActions(path)

        if problem.isGoalState(next_state):
            return path
        
        if current_cost <= closed_cost.get(next_state, float('inf')):   # if next_state not in closed_cost or current_cost <= closed_cost[next_state]
        
            for successor, action, _ in problem.getSuccessors(next_state):
                new_path = path + [action]
                new_cost = problem.getCostOfActions(new_path)

                if new_cost < closed_cost.get(successor, float('inf')):
                    closed_cost[successor] = new_cost
                    frontier.push(
                        (successor, new_path), 
                        new_cost + heuristic(successor, problem)
                    )

    print('Error: Goal state not found')
    return []
    # util.raiseNotDefined()

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
