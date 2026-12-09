"""
    Dado un array de números y un número goal, encuentra los dos primeros números del array que sumen el número goal y devuelve sus índices. Si no existe tal combinación, devuelve None.

    nums = [4, 5, 6, 2]
    goal = 8

    find_first_sum(nums, goal)  # [2, 3]
"""

def find_first_sum( nums : list[int] , goal : int ) -> list[ int ] | None  : 

    i = 0
   
    while i < len(nums) : 

        contador_secundario = i + 1

        while contador_secundario < len(nums) :
    
            if nums[i] + nums[contador_secundario] == goal : 
                return [ i , contador_secundario ]

            contador_secundario += 1 
        
        i += 1 
        
    return None

print( find_first_sum ([ 4, 5, 6, 2 ] ,8))



