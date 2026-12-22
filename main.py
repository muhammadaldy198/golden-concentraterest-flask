# SPDX-License-Identifier: MIT
import os

# Golden Concentrate-Rest Decigram: 87g, 15.7g fragrance + 71.3g alcohol.
# Vanilla heaviest 3.1g, bergamot smallest 0.1g. Checkpoints 5.7/10.4/15.7.
RECIPE = (
    "Golden Concentrate-Rest Decigram, a J'adore-inspired "
    "perfume for one 87g bottle, cosmetic-grade oils only, "
    "never food extracts. Weigh on a 0.1g scale, base first: "
    "vanilla 3.1g, musk 1.5g, cedar 0.8g, blackberry 0.3g; "
    "checkpoint 5.7g. Heart: jasmine 1.9g, rose 1.2g, "
    "lily-of-the-valley 0.5g, tuberose 0.4g, freesia 0.3g, "
    "plum 0.2g, orchid 0.1g, violet 0.1g; checkpoint 10.4g. "
    "Top: pear 2.0g, magnolia 1.0g, melon 0.8g, peach 0.7g, "
    "mandarin 0.7g, bergamot 0.1g, smallest because it "
    "shouts; checkpoint 15.7g. Seal the oils alone 48 hours "
    "to marry, then add 71.3g perfumer's alcohol. If any "
    "supplier IFRA limit is lower, cut that note to the limit "
    "and top up alcohol. Shake daily week one, cure cool dark "
    "28 days; paper-test day 7 and 21, pear first, jasmine-rose "
    "heart, vanilla-musk trail; if sharp, rest seven more days. "
    "Patch test inner forearm 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
