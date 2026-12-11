class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {i: [] for i in range(numCourses)}
        for crs, preq in prerequisites:
            adjList[crs].append(preq)
        
        print(adjList)

        visited = set()
        def dfs(i):
            if i in visited:
                return False
            if adjList[i] == []:
                return True

            visited.add(i)
            for pre in adjList[i]:
                if not dfs(pre):
                    return False

            visited.remove(i)
            adjList[i] = []
            
            return True


        for i in range(numCourses):
            if not dfs(i):
                return False
        return True


# now we need to run dfs on each of the courses (cuz what if the graph is disconnected)

#first lets build  the graph, the adj list