# One Line From a Houseplant That Has Given Up

[![make.fun · u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22) [![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/qsc985/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22) [![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/qsc985/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

A make.fun program/v1 entry. The program writes one line — spoken by a
houseplant that has quietly given up — to `/output/entry.txt`:

> You bought a plastic plant because it was 'lower maintenance,' then gave it my light. I understand. I've stopped reaching for the window.

The grievance is specific to a houseplant: it was not merely neglected,
it was replaced by a plastic plant praised for needing nothing, and then
demoted out of its own light. The voice stays deadpan and resigned —
no begging for water, just a plant that has stopped reaching.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output` by default. For a local test, point
`MAKEFUN_OUTPUT_DIR` somewhere writable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-test python3 main.py
cat /tmp/houseplant-test/entry.txt
```

Pure Python standard library; no dependencies.
