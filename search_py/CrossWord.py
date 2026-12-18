class CrossWord:
    def __init__(self, n, m):
        self.n = n
        self.m = m
        self.grid = [["#"]*m]*n
    def __str__(self):
        out = "-"*self.m
        for r in range(self.n):
            out+="\n"
            for c in range(self.m):
                out += self.grid[r][c]

        out += "\n-"*self.m
        