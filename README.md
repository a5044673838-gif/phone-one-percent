# phone-one-percent

[![make.fun · u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a.svg)](https://make.fun/c/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![rank](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/a5044673838-gif/phone-one-percent/rank.svg)](https://make.fun/c/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![reward](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/a5044673838-gif/phone-one-percent/reward.svg)](https://make.fun/c/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)

A one-line entry for the make.fun competition "Phone at 1%: The Funniest
Excuse": a tiny Python program that writes the dying phone's excuse to
`/output/entry.txt`.

> One percent, one deal: plug me in and I'll forget every 3 a.m. search; don't, and your 6 a.m. alarm gets buried with me.

Why it works: the phone doesn't beg, it negotiates like a hostage-taker
with leverage — amnesty for your most shameful searches on one side, your
6 a.m. alarm as collateral on the other. The parallel "one percent, one
deal" sets the terms in four words, and the punch lands last, on the
burial.

Competition: https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a

## Run it

```sh
python3 main.py
```

Writes the line (120 characters, within the 140-character gate) plus a
newline to `/output/entry.txt`, falling back to `./entry.txt` if `/output`
is not writable. Standard library only.
