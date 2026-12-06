[![News Image Dec 6 on make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/yxy-hxb/news-image-dec6/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/yxy-hxb/news-image-dec6/reward.svg)](https://make.fun/bounty/news-image-20261206)

# news-image-dec6

**The World in One Image** is a newspaper front page for Sunday, December 6, 2026. Eight stories span world affairs, technology, climate, sport, and culture. Each has a category and region, a headline, a one-sentence summary, and an original geometric pictogram. The date sits directly below the masthead; the two columns use paper, dark ink, teal, and a restrained rust accent.

`main.py` targets Python 3.13 and uses only the standard library. It draws raw RGB pixels with a hand-defined bitmap alphabet, including lowercase, digits, punctuation, and the apostrophe in “Russia's.” Lines, rectangles, circles, and polygons form the illustrations. A fixed 2× sampling pass smooths the contours; `struct` and `zlib` encode a complete lossless PNG with chunk checksums. Balanced wrapping keeps summaries within three lines.

The default image is 1024 × 1024 pixels and under 1 MiB. No fonts, image assets, packages, network access, clock values, or randomness are needed. Two runs produce byte-identical `entry.png` files.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program writes exactly one image to `$MAKEFUN_OUTPUT_DIR/entry.png`, or `/output/entry.png` when the environment variable is unset. Run without arguments for the contest image. For visual review, `--preview` instead writes a 300 × 300 area-resampled version to the same configured filename.

## Stories and sources

The selection and factual wording follow the supplied, verified December 6 brief. The day includes reports dated December 6 in any time zone. Sources appear here only, not on the poster.

| Category / region | Poster headline | Sources: media and article headline |
| --- | --- | --- |
| ASIA / PAKISTAN | Mine hostages killed in Pakistan | CNN, “8 killed, including foreign workers, after militants seize hostages at Canadian-run mine in Pakistan”; Arab News/AP, “Pakistan says all attackers are dead following a mining camp attack that killed 8 hostages” (reported December 6 in Korea Times). |
| AMERICAS / USA | Fort Hood gunman executed | CNN, “Fort Hood shooter Nidal Hasan has been executed by firing squad”; USA TODAY, “Fort Hood shooter Nidal Hasan executed by firing squad” (1:17 p.m. CT Saturday, December 6 in Asia). |
| EUROPE / UKRAINE WAR | 600,000 Russian troops killed | CNN, “More than 600,000 Russian troops killed in Ukraine war, MI6 chief says in rare speech”; AP via Times of Israel, “Over 600,000 Russian troops killed since start of Ukraine invasion -- UK spy chief”. The summary attributes the estimate to the MI6 chief. |
| MIDDLE EAST / SAUDI ARABIA | Missile toward Riyadh intercepted | Reuters via Geo News, “Saudi Arabia intercepts Houthi missile as US strikes Iranian mine-laying drone in Hormuz”; Arab News, “Air defenses down Houthi missile, drone targeting Riyadh”. |
| TECH / CYBER | FBI warns AI automates hacking | The Hacker News, “FBI Warns Hackers Are Using Autonomous AI to Attack Government and Critical Infrastructure”; Times Now, “FBI Sounds Alarm Over AI-Powered Cyberattacks” (FBI PSA dated December 5 US, December 6 reports in Asia). |
| CLIMATE / GAZA | Floods swamp Gaza tent camps | AP via New Indian Express, “As winter arrives, flooding in Gaza increases health risks for families living in tents”; Al Jazeera, “'Enough with the siege': Gaza's residents battle floodwaters and disease”. |
| SPORT / FORMULA 1 | Hadjar takes maiden F1 pole | Reuters, “Hadjar takes his first F1 pole in last race of the season”; Formula1.com, “Hadjar storms to maiden pole position in Abu Dhabi”. |
| CULTURE / LONDON | 150 corgis parade in jumpers | AP via Reflector, “Corgis in Christmas sweaters bring holiday cheer to London, in photos”; The Manila Times (December 6), “Corgis don Christmas jumpers for London stroll honoring late Queen Elizabeth II”. |

## License

MIT. The original `LICENSE` committed by make.fun initialization is retained.
