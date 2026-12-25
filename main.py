# Exact minimum set cover: entry for the make.fun bounties
# "Exact Set Cover Benchmark (Python)" and
# "Set Cover Blitz: Minimum Subsets in Least CPU".
# Reads each <id>.in in the input directory (MAKEFUN_INPUT_DIR, else
# /input) and writes one answer line per instance to <id>.out in the
# output directory (MAKEFUN_OUTPUT_DIR, else /output): the fewest
# subsets covering the universe, or -1 when some element is in none.
#
# Method: subsets as bitmask ints. Per instance: drop empty, duplicate
# and dominated subsets; bound above by greedy plus redundant-subset
# removal; bound below by subset sizes and by dual weights (coordinate
# ascent on the fractional packing LP, starting from uniform weights);
# then iterative-deepening DFS from the lower bound, branching on the
# uncovered element in the fewest subsets, candidates by descending
# gain, pruned by two greedy packing bounds (elements no two of which
# share a subset, in degree order and in neighbourhood-size order),
# the size bound, and a transposition table of failed uncovered masks
# with the largest room they failed in.
import os
from operator import neg


def solve_one(U, masks):
    full = (1 << U) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    masks = list({m for m in masks if m})
    masks.sort(key=int.bit_count, reverse=True)
    kept = []
    for m in masks:
        for k in kept:
            if m | k == k:
                break
        else:
            kept.append(m)
    masks = kept
    elem_masks = [[] for _ in range(U)]
    elem_union = [0] * U
    elem_idx = [[] for _ in range(U)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            e = b.bit_length() - 1
            elem_masks[e].append(m)
            elem_union[e] |= m
            elem_idx[e].append(i)
            mm ^= b
    sizes = [m.bit_count() for m in masks]
    pref = [0]
    for s in sizes:
        pref.append(pref[-1] + s)
    # Dual weights: w_e >= 0 with every subset's weights summing to at
    # most 1, so sum(w) bounds any cover from below.
    maxsize = sizes[0]
    wsum = U / maxsize
    slack = [1.0 - m.bit_count() / maxsize for m in masks]
    for e in range(U):
        d = min(slack[i] for i in elem_idx[e])
        if d > 1e-12:
            wsum += d
            for i in elem_idx[e]:
                slack[i] -= d
    order_e = sorted(range(U), key=lambda e: len(elem_masks[e]))
    pack_orders = [
        [(1 << e, elem_union[e]) for e in order_e],
        [(1 << e, elem_union[e])
         for e in sorted(range(U), key=lambda e: elem_union[e].bit_count())],
    ]
    order_eb = [(e, 1 << e) for e in order_e]
    # Greedy upper bound, then drop redundant subsets from the cover.
    uncovered = full
    chosen = []
    while uncovered:
        best = max(masks, key=lambda m: (m & uncovered).bit_count())
        chosen.append(best)
        uncovered &= ~best
    for s in list(chosen):
        rest = 0
        for t in chosen:
            if t is not s:
                rest |= t
        if rest == full:
            chosen.remove(s)
    ub = len(chosen)
    lb = 0
    while pref[lb] < U:
        lb += 1
    wlb = int(wsum)
    if wsum - wlb > 1e-9:
        wlb += 1
    if wlb > lb:
        lb = wlb
    if lb >= ub:
        return ub
    failed = {}

    def dfs(uncovered, room):
        if not uncovered:
            return True
        if room <= 0:
            return False
        if failed.get(uncovered, -1) >= room:
            return False
        if pref[room] < uncovered.bit_count():
            return False
        for order in pack_orders:
            blocked = 0
            pk = 0
            for bit, eu in order:
                if uncovered & bit and not blocked & bit:
                    pk += 1
                    if pk > room:
                        return False
                    blocked |= eu
                    if blocked & uncovered == uncovered:
                        break
        for e, bit in order_eb:
            if uncovered & bit:
                best_e = e
                break
        cands = elem_masks[best_e]
        gains = [s & uncovered for s in cands]
        pairs = sorted(zip(map(neg, map(int.bit_count, gains)),
                           range(len(cands))))
        for _, j in pairs:
            if dfs(uncovered & ~cands[j], room - 1):
                return True
        failed[uncovered] = room
        return False

    for limit in range(lb, ub):
        if dfs(full, limit):
            return limit
    return ub


def main():
    e = os.environ
    I = e.get('MAKEFUN_INPUT_DIR', '/input')
    O = e.get('MAKEFUN_OUTPUT_DIR', '/output')
    for f in os.listdir(I):
        if not f.endswith('.in'):
            continue
        data = open(I + '/' + f, 'rb').read()
        nums = list(map(int, data.split()))
        pos = 1
        out = []
        append = out.append
        for _ in range(nums[0]):
            U = nums[pos]
            M = nums[pos + 1]
            pos += 2
            masks = []
            mappend = masks.append
            for _ in range(M):
                k = nums[pos]
                pos += 1
                m = 0
                for x in nums[pos:pos + k]:
                    m |= 1 << x
                pos += k
                mappend(m)
            append(str(solve_one(U, masks)))
        with open(O + '/' + f[:-2] + 'out', 'wb') as g:
            g.write(('\n'.join(out) + '\n').encode())


main()
