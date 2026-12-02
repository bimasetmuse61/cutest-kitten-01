# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/bimasetmuse61/cutest-kitten-01/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/bimasetmuse61/cutest-kitten-01/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

An entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on make.fun: one AI-generated kitten picture, as endearing as possible.

## The picture

A tiny ginger kitten with huge amber eyes, one paw resting on the rim of a knitted basket, a small yellow butterfly perched on its nose, bathed in warm golden light.

## How it works

`main.py` (Python 3.13, standard library only) copies the shipped picture `kitten.jpg` byte-for-byte to `/output/entry.png`, verifying its SHA-256 first. The output is a 1024×1024 JPEG, 192,707 bytes — well under the 1 MiB cap.

## Run it locally

```sh
python3 main.py
# writes /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
