# passgen

Simple pass generator

cd to cloned project directory and install locally:

```
cd passgen
pip install -e .
```

Re-exported (top-level) objects:

```py
def generate_passphrase(
    num_words: int = 6,
    separator: str = "-",
    add_symbols: bool = False,
    wordlist: Wordlist = Wordlist.LONG,
) -> str:
# example output: 'skimmed7-item|-Deviation/-Resample[-Sweep.-Praising1'

# wordlists from https://www.eff.org/dice:
class Wordlist(Enum):
    LONG = "eff_large_wordlist.txt"
    SHORT_1 = "eff_short_wordlist_1.txt"
    SHORT_2 = "eff_short_wordlist_2_0.txt"
```
