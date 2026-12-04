class Solution:
    def canComplete(self, visitedSet, node, graph):
        # Case where we visit one we already visited
        if visitedSet[node] == 1:
            return False 
        
        visitedSet[node] = 1

        if node in graph:
            for neighbor in graph[node]:
                if visitedSet[neighbor] != 2:
                    canComplete = self.canComplete(visitedSet, neighbor, graph)

                    if not canComplete:
                        return False


        visitedSet[node] = 2

        return True


    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = [0] * numCourses
        adjacencyList = {}

        for (a, b) in prerequisites:
            if a not in adjacencyList:
                adjacencyList[a] = [b]
            else:
                adjacencyList[a].append(b)
        
        for course in adjacencyList:
            if self.canComplete(visited, course, adjacencyList) is False:
                return False
        
        return True