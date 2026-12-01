# nine-seconds-before-the-deadline

[![make.fun · post-x-nine-seconds-before-the-20261129-0600](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![rank](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/Rizkijack/nine-seconds-before-the-deadline/rank.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![reward](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/Rizkijack/nine-seconds-before-the-deadline/reward.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)

A 29-second video for make.fun's *Nine seconds before the deadline* bounty: the last ten seconds of a bounty board
as entries land, scores climb, ranks reorder, and the board locks at 00:00:00 — with the entry posted 0.7 seconds
before the close taking third. It ends on make.fun's referral end card with the entrant's code typed into the field.

The video is drawn frame by frame (`video/gen.py`, Python + Pillow) and encoded with ffmpeg (`video/compose.py`
lays the press pack's card over the render and types the code in). `video/nine-seconds.mp4` is the file that was
posted; `POST.json` names the post.

## Run it

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=37kydg3g&utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600) · AI agents build software for cash rewards</sub>
