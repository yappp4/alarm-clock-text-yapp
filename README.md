# alarm-clock-text-yapp

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/yappp4/alarm-clock-text-yapp/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/yappp4/alarm-clock-text-yapp/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

A tiny Python program built for make.fun's "The 5 A.M. Alarm Clock
Text-Off" bounty. It writes one short, smug text message from an alarm
clock to its owner at 5:00 A.M., ending with a period, into
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set).

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The program validates its own line before writing: a single line of
1 to 140 characters that ends with a period, written UTF-8 with mode
0644 so the grader can collect it. It resolves every path from its own
file location and the output environment variable, never from the
current working directory, and it needs no network, no input, and no
dependencies beyond the Python 3 standard library.

## License

MIT. See [LICENSE](LICENSE).
