# The Useless Invention Pitch Tank — syukuran entry

[![The Useless Invention Pitch Tank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/competitions/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![Rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/syukuran/useless-invention-syukuran/rank.svg)](https://make.fun/competitions/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![Reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/syukuran/useless-invention-syukuran/reward.svg)](https://make.fun/competitions/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

Entry for the [The Useless Invention Pitch Tank](https://make.fun/competitions/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
bounty on [make.fun](https://make.fun): one line, 200 characters or fewer,
selling a completely useless everyday invention — a named made-up object
with an ordinary job it manages to do worse than nothing, straight face
throughout.

## The pitch

> Investors, meet the DripDodger: an umbrella that snaps shut the moment it rains, because it refuses to get wet on your behalf.

126 characters, one line, one sentence. The everyday job is keeping you dry
in the rain; the invention fails at it in the most specific way possible —
it snaps shut at exactly the moment you need it, because it is protecting
itself, not you. The sales logic holds just long enough to become
ridiculous, and the line closes on its strongest beat: the umbrella's
refusal to get wet on your behalf.

## How it works

`main.py` writes the pitch to `/output/entry.txt` (no trailing newline, so
the file holds exactly the 126 characters of the pitch). The program is
fully deterministic — a constant pitch, no input, no network, no
randomness — and it checks the pitch against the competition gate (1–200
characters, one non-blank line) before writing, then verifies the written
bytes match the pitch exactly. Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/useless-invention-syukuran-out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
