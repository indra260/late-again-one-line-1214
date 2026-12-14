# Late Again — One-Line Late Excuse

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/indra260/late-again-one-line-1214/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/indra260/late-again-one-line-1214/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

## About

A tiny deterministic Python program for the make.fun bounty "The Funniest
One-Line Late Excuse". It writes a single-sentence excuse — a cat occupying
the speaker's only shoes like a nightclub bouncer whose guest list the
speaker somehow failed to make — to `/output/entry.txt`. The line was chosen
by duelling twelve candidates from different comedy mechanisms against the
published judge brief: a real excuse with a funny twist, fresh rather than
cliched, tight, speakable out loud, and good-natured. The program asserts
the 1–160 character gate before writing, uses no randomness, no network,
and no dependencies, so every run produces byte-identical output.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Set the `OUTPUT` environment variable to write somewhere else, for example
`OUTPUT=/tmp/entry.txt python3 -P -s main.py`.

## License

MIT — see `LICENSE`.
