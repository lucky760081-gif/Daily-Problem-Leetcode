class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]
        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo(graph, indegree):
            queue = [i for i in range(len(indegree)) if indegree[i] == 0]
            result = []
            front = 0

            while front < len(queue):
                node = queue[front]
                front += 1
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)

            return result if len(result) == len(indegree) else []

        group_order = topo(group_graph, group_indegree)
        item_order = topo(item_graph, item_indegree)

        if not group_order or not item_order:
            return []

        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result
        