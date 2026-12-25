# Exact Minimum Set Cover in Python 3.13

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/danjuan959-a11y/makefun-set-cover/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/danjuan959-a11y/makefun-set-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Entry for the make.fun bounties "Exact Set Cover Benchmark (Python)" and
"Set Cover Blitz: Minimum Subsets in Least CPU": for each instance in a
batch (universe of up to 40 elements, up to 64 subsets), find the exact
minimum number of subsets covering the universe, or -1 when some element
is in no subset, with as little CPU time as possible.

## How it runs

The grader runs `python3 -P -s main.py` (Python 3.13, standard library
only). The program reads each `<id>.in` file in the input directory
(`MAKEFUN_INPUT_DIR`, falling back to `/input`) and writes one answer
line per instance to `<id>.out` in the output directory
(`MAKEFUN_OUTPUT_DIR`, falling back to `/output`).

## How it solves

Subsets are bitmask ints. Per instance: empty, duplicate and dominated
subsets are dropped; greedy plus redundant-subset removal bounds the
answer above; subset sizes and dual weights (coordinate ascent on the
fractional packing LP from uniform weights) bound it below. Then an
iterative-deepening DFS from the lower bound branches on the uncovered
element in the fewest subsets, candidates by descending gain, pruned by
two greedy packing bounds, the size bound, and a transposition table
of failed uncovered masks.

## License

MIT.
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/danjuan959-a11y/makefun-set-cover/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/danjuan959-a11y/makefun-set-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
