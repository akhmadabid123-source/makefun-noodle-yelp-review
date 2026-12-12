"""The instant noodle packet's one-line Yelp review of its owner (v2).

Revision decision, re-judged in swapped order against the brief's criteria
(Yelp + star first, packet first person, that night's detail, fresh angle,
one payoff): the expiry/sink finalist stacks three gags and risks the
one-payoff criterion; the last-of-the-12-pack finalist sits in the crowded
emergency lane; the teeth/spacebar finalist leans on the brief's own
essay-due-at-nine example. The bought-for-guests line still wins on every
criterion in order -- the setup sells the wrong reading (a packet kept for
company), the scene pins that particular night (2:11, yesterday's hoodie,
one sock, 47 tabs), and the funniest clause arrives as a consequence of
the whispered plea rather than a second joke: the rice cooker already
knows. So v2 keeps the line word for word and only rebuilds the program
around it, modelling the scene as arrival + evidence so each Yelp part is
named, with the one-line / length gate checked before anything is
written to /output/entry.txt.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Review:
    """A Yelp review in the packet's voice: rating, scene, verdict."""

    rating: str
    setup: str
    arrival: str
    evidence: str
    plea: str
    verdict: str

    def render(self) -> str:
        line = (
            f"{self.rating}: {self.setup}. {self.arrival} \u2014 "
            f"{self.evidence}, whispering '{self.plea}.' {self.verdict}"
        )
        assert "\n" not in line, "entry must be a single line"
        assert 1 <= len(line) <= 199, f"entry is {len(line)} characters"
        return line


REVIEW = Review(
    rating="One star",
    setup="I was bought for guests",
    arrival="At 2:11 there were no guests",
    evidence="just him in yesterday's hoodie and one sock, 47 tabs open",
    plea="don't tell the rice cooker",
    verdict="I won't. It knows.",
)


def main() -> None:
    line = REVIEW.render()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
