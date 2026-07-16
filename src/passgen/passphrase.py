import secrets
import string
from enum import Enum
from importlib.resources import files
from functools import cache


# wordlists from https://www.eff.org/dice
class Wordlist(Enum):
    LONG = "eff_large_wordlist.txt"
    SHORT_1 = "eff_short_wordlist_1.txt"
    SHORT_2 = "eff_short_wordlist_2_0.txt"


@cache
def load_wordlist(wordlist: Wordlist = Wordlist.LONG) -> dict[str, str]:
    """Load EFF wordlist into a dictionary (cached)"""
    path = files("passgen").joinpath(wordlist.value)
    words = {}

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            key, word = line.split(maxsplit=1)
            words[key] = word

    return words


def random_diceware_key(num_dice: int = 5, num_sides: int = 6) -> str:
    """Generate a random n-dice key (e.g. 36245)"""
    return "".join(str(secrets.randbelow(num_sides) + 1) for _ in range(num_dice))


def generate_passphrase(
    num_words: int = 6,
    separator: str = "-",
    add_symbols: bool = False,
    wordlist: Wordlist = Wordlist.LONG,
) -> str:
    """Generate a Diceware passphrase"""
    words = load_wordlist(wordlist)
    num_dice = 5 if wordlist == Wordlist.LONG else 4  # short wordlists
    num_sides = 6

    generated_words = [
        words[random_diceware_key(num_dice, num_sides)] for _ in range(num_words)
    ]
    passphrase = ""

    # add some complexity
    if add_symbols:
        symbols = string.digits + string.punctuation

        for word in generated_words:
            symbol = secrets.choice(symbols)
            cap_first_char = bool(secrets.randbits(1))

            if cap_first_char:
                word = word.capitalize()

            passphrase += word + symbol + separator

        # remove extra separator at end
        passphrase = passphrase.removesuffix(separator)
    else:
        passphrase = separator.join(generated_words)

    return passphrase
