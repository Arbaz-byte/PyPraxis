class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        order = []
        graph = defaultdict(list)

        for a, b in prerequisites:
            graph[a].append(b)
        
        UNIVISTED, VISITING, VISITED = 0, 1, 2
        states = [UNIVISTED] * numCourses

        # True if no cycle, False othervise
        def dfs(node):
            if states[node] == VISITING: return False # Cycle
            if states[node] == VISITED: return True # No cylce

            states[node] = VISITING
            for nei in graph[node]:
                if not dfs(nei):
                    return False # Cycle
            states[node] = VISITED
            order.append(node)

            return True # No cycle
        
        for i in range(numCourses):
            if not dfs(i): # Found cycle 
                return []
            
        return order

        # Time and space : O(V + E)
