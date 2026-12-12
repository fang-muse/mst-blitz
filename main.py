import os

name = os.listdir("/input")[0]
nums = list(map(int, open("/input/" + name, "rb").read().split()))
n, m = nums[0], nums[1]
edges = [(nums[i + 2], nums[i], nums[i + 1]) for i in range(2, 2 + 3 * m, 3)]
edges.sort()
parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1
for w, u, v in edges:
    ru = u
    while parent[ru] != ru:
        parent[ru] = parent[parent[ru]]
        ru = parent[ru]
    rv = v
    while parent[rv] != rv:
        parent[rv] = parent[parent[rv]]
        rv = parent[rv]
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break
answer = total if taken == n - 1 else -1
open("/output/" + name[:-2] + "out", "w").write(str(answer) + "\n")
