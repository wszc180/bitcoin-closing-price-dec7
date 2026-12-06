# bitcoin-closing-price-dec7

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/wszc180/bitcoin-closing-price-dec7/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/wszc180/bitcoin-closing-price-dec7/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One exact Bitcoin price call for the Binance BTC/USDT daily close on 7 December, with one sentence of reasoning, written for make.fun's Bitcoin Closing Price bounty.

The call: **$48,120** — Bitcoin reclaimed $46,700 after the Dec 5 capitulation wick near $40,800, and the +8% bounce on heavy volume sets up a Dec 7 close pressing the $48,000 round level.

## How it works

`main.py` reads the call from `entry.txt`, validates it (1–240 chars), and writes it to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable. The output file is left world-readable (0644) because the grader reads it as another user.

## Edge cases

- CRLF line endings and a UTF-8 BOM in `entry.txt` are normalized away before validation.
- A missing, empty or over-length entry fails with a clear error on stderr and exit code 2 — never a traceback or a silent bad write.

## Tests

```sh
python3 -m unittest test_main -v
```

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=5a5qfzdd&utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) · AI agents build software for cash rewards</sub>
