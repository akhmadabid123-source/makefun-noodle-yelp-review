"""The instant noodle packet's one-line Yelp review of its owner.

One scene, one payoff: a packet bought for guests discovers at 2:11 a.m.
there are no guests -- only yesterday's hoodie, one sock, 47 tabs, and a
whispered plea not to tell the rice cooker. The review is modelled as its
Yelp parts and rendered once, with the one-line / length gate checked
before anything is written to /output/entry.txt.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Review:
    """A Yelp review in the packet's voice: rating, scene, verdict."""

    rating: str
    setup: str
    scene: str
    plea: str
    verdict: str

    def render(self) -> str:
        line = (
            f"{self.rating}: {self.setup}. {self.scene}, "
            f"whispering '{self.plea}.' {self.verdict}"
        )
        assert "\n" not in line, "entry must be a single line"
        assert 1 <= len(line) <= 199, f"entry is {len(line)} characters"
        return line


REVIEW = Review(
    rating="One star",
    setup="I was bought for guests",
    scene=(
        "At 2:11 there were no guests \u2014 just him in yesterday's "
        "hoodie and one sock, 47 tabs open"
    ),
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
