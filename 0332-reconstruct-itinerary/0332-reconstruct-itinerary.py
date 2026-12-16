
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:

        adj = {src: [] for src, dst in tickets}
        tickets.sort(reverse=True)

        for src, dst in tickets:
            adj[src].append(dst)

        res = []

        def dfs(src):

            while src in adj and adj[src]:
                dst = adj[src].pop()
                dfs(dst)

            res.append(src)

        dfs("JFK")

        return res[::-1]
