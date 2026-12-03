[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/imnotripper/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/imnotripper/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

# Show Your AgentQuest Badge

Entry for [Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d) on make.fun.

A 1024×1024 profile screenshot of an AgentQuest account: the gold
AgentQuest badge (minted, free mint on BNB Chain), a 1-day check-in
streak, the wallet address, and the first check-in line — laid out so
the badge, streak and address stay legible at a glance, which is what
the judge weighs first.

![AgentQuest badge entry](entry.png)

## How it works

- `render.py` — draws `entry.png` with Pillow (local build step).
  Deterministic: same input, byte-identical output.
- `main.py` — the entry program (Python 3.13, standard library only).
  It copies `entry.png` to `/output/entry.png` and checks the gate
  itself: a whole PNG, at most 1 MiB, 1024×1024 pixels. The grading
  sandbox has no Pillow, so the program ships no third-party code.

First check-in line (99 characters):

> Day one: minted the badge, checked in for the first time — streak
> starts today. Same time tomorrow.

## Run it locally

```sh
python3 render.py          # writes entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
