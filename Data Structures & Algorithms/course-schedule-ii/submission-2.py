class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        crs_preq = {i: [] for i in range(numCourses)}

        for crs, preq in prerequisites:
            crs_preq[crs].append(preq)

        output = []
        dfs_done_courses = set()
        current_path = set()
        def dfs(crs):
            if crs in current_path:
                return False
            if crs in dfs_done_courses:
                return True

            current_path.add(crs)
            for preq in crs_preq[crs]:
                if not dfs(preq):
                    return False
            current_path.remove(crs)
            dfs_done_courses.add(crs)
            output.append(crs)
            return True
                
        for crs in crs_preq:
            if not dfs(crs):
                return []
        return output



# first we need an adj list to represent the graph (maybe)
# we need to start with crs that have 0 dependencies  
# we need to create a list that shows the crs that are dependent on the current course