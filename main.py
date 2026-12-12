"""Shortest Path Blitz solver.

Reads the single case file in /input, writes answers to /output.
Per distinct query source: Dijkstra with early stop once every target
of that source is settled. Edges and heap entries are packed into
single ints (weight/dist << 17 | node) to avoid tuple allocation;
when the largest edge weight is small (<= 256) a circular-bucket
Dial search replaces the binary heap. Exact integer arithmetic
throughout (answers can pass 2**53).
"""
import os
from heapq import heappop, heappush

INF = 1 << 62
MASK = (1 << 17) - 1


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return []
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    maxw = 0
    e_end = 3 + 3 * m
    for u, v, w in zip(nums[3:e_end:3], nums[4:e_end:3], nums[5:e_end:3]):
        adj[u].append((w << 17) | v)
        if w > maxw:
            maxw = w
    by_src = {}
    qi = 0
    for s, t in zip(nums[e_end::2], nums[e_end + 1::2]):
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, qi)]
        else:
            lst.append((t, qi))
        qi += 1
    ans = [0] * q
    # Few sources: a fresh dist list per source (C-speed fill) beats
    # tracking touched nodes. Many sources: reset only touched nodes.
    fresh = len(by_src) <= 16
    dist = [INF] * n
    use_dial = maxw <= 256
    push = heappush
    pop = heappop
    for s, queries in by_src.items():
        targets = {t for t, _ in queries}
        remaining = len(targets)
        if fresh:
            dist = [INF] * n
            touched = None
        else:
            touched = [s]
        dist[s] = 0
        if use_dial:
            nb = maxw + 1
            buckets = [[] for _ in range(nb)]
            buckets[0].append(s)
            inq = 1
            d = 0
            bi = 0
            while inq and remaining:
                b = buckets[bi]
                if not b:
                    bi += 1
                    if bi == nb:
                        bi = 0
                    d += 1
                    continue
                u = b.pop()
                inq -= 1
                if dist[u] != d:
                    continue
                if u in targets:
                    remaining -= 1
                    if not remaining:
                        break
                for e in adj[u]:
                    v = e & MASK
                    nd = d + (e >> 17)
                    if nd < dist[v]:
                        if touched is not None and dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        buckets[nd % nb].append(v)
                        inq += 1
        else:
            heap = [s]
            while heap and remaining:
                x = pop(heap)
                u = x & MASK
                d = x >> 17
                if d != dist[u]:
                    continue
                if u in targets:
                    remaining -= 1
                    if not remaining:
                        break
                for e in adj[u]:
                    v = e & MASK
                    nd = d + (e >> 17)
                    if nd < dist[v]:
                        if touched is not None and dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd << 17) | v)
        for t, qi in queries:
            dt = dist[t]
            ans[qi] = dt if dt != INF else -1
        if touched is not None:
            for u in touched:
                dist[u] = INF
    return ans


def main():
    names = os.listdir('/input')
    name = names[0]
    for cand in names:
        if cand.endswith('.in'):
            name = cand
            break
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    ans = solve(data)
    out_name = (name[:-3] if name.endswith('.in') else name) + '.out'
    os.makedirs('/output', exist_ok=True)
    path = '/output/' + out_name
    with open(path, 'wb') as f:
        f.write(('\n'.join(map(str, ans)) + '\n').encode())
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


main()
