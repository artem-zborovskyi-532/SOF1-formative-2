# 4 (10 marks) Recursion
#     The code for this question must be written in the provided file question_4.py.
#
#     Warning: if the implemented function for this question is not recursive, a mark of 0 will be
#     awarded. The aim of the exercise is to check if a game level is feasible or not. The game is a
#     simple 2D platform composed of springboards with power ups and deadly traps (represented by
#     mines). The power ups’ number below the springboard represents the player’s maximum jump
#     length from that board. The aim of the game is to depart from the first springboard and arrive to
#     the last one without stepping on a mine. Figure 1 shows a game level that is feasible, whereas
#     Figure 2 shows a game level that a player cannot win.
#  
#       3   1   2   mine    4   mine    1
# 
#     Figure 1: Example of a game level that is feasible. One solution is to jump 2 steps from index 0
#     to 2, then 2 steps from index 2 to 4 and finally another 2 steps to the last index.
#
#       3   2   1   mine    2   mine    2
#
#     Figure 2: Example of a game level that is impossible to complete. Whatever the choice you make,
#     you will always arrive at index 3 which is a deadly trap. It is therefore impossible to
#     reach the last index.
#
#     To represent the level, we have chosen a list of non-negative integers. The starting point of the
#     level is at the first index of the list, and the exit is at the last index of the list. The numbers in the
#     list represent the power up of the springboard at that position. A mine is represented by the
#     value 0. In this context, if the element at the last index is 0 then the level is not feasible. For
#     example, the board shown in Figure 1 is represented by the list [3,1,2,0,4,0,1]. Similarly,
#     the board shown in Figure 2 is represented by the list [3,2,1,0,2,0,2].
#
#     (i) [10 marks] Implement a recursive function check_level(level) that takes a list of
#     positive integers representing a game level and returns True if the level is feasible, False
#     otherwise. The efficiency of the solution does not matter, you should implement a brute force
#     approach that tries all possible cases.

def check_level(level:list[int]) -> bool:
    n = len(level)

    if n == 0 or level[0] == 0:
        return False

    def can_reach(i):
        if i == n - 1:
            return level[i] != 0

        if i >= n or level[i] == 0:
            return False

        max_jump = level[i]

        for jump in range(1, max_jump + 1):
            if can_reach(i + jump):
                return True

        return False

    return can_reach(0)