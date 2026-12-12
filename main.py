"""Your Wallet the Day After Payday: One Honest Line.

Drafts considered:
1. Yesterday I held a salary; today I hold a bakso receipt and a promise.
2. Payday was 26 hours ago: rent, mum's 'pinjam dulu', skincare, no rice.
3. The kos, the listrik token, and 'kopi sebentar' for three friends.
4. Full of promises: 'besok kuganti', cicilan motor, self-care shoes.
5. Sultan yesterday; Rp3,200 and a Pertalite receipt today.
6. The cat eats premium food while its owner eats instant noodles.

The last angle won: a specific amount, an exact purchase, a named
promise, and a contrast no generic "I'm broke" line can copy.
"""

import os

LINE = (
    "Baru kemarin gajian, aku sultan. Hari ini isiku Rp4.700: "
    "kucingnya makan pakan premium Rp212.000, pemiliknya mi instan, "
    "kakaknya masih menunggu 'transfer nanti ya'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
