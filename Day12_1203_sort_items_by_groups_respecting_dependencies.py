
class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Step 3: Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[i] == group[prev]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Topological Sort
        def topoSort(graph, indegree):
            queue = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.pop(0)
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            if len(result) == len(indegree):
                return result

            return []

        # Step 5: Sort groups and items
        sortedGroups = topoSort(groupGraph, groupIndegree)
        sortedItems = topoSort(itemGraph, itemIndegree)

        if not sortedGroups or not sortedItems:
            return []

        # Step 6: Group items together
        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Step 7: Final answer
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer
