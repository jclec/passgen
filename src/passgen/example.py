from .passphrase import generate_passphrase, Wordlist


if __name__ == "__main__":
    print(
        generate_passphrase(
            num_words=2,
            separator="_",
            add_symbols=True,
            wordlist=Wordlist.SHORT_2,
        )
    )
