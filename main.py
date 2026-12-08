"""BTC Tomorrow call — rebuilt after the bounty opened (8 Dec 2026).

Reference price and catalyst, 8 Dec 2026 (checked by web search):
- BTC ~$47,600 (Binance BTC/USDT $47,600.01 at 2026-12-08 06:38 UTC;
  Coinbase $47,600 at 06:28 UTC; CoinGecko ~$47,032-47,300 the same morning).
- 24h range $45,867-$48,767. BTC is down ~20% in December and ~37% over
  one month after a quantum-cryptography fear selloff; the bounce was
  sparked by BlackRock, Fidelity, Coinbase and Strategy backing
  post-quantum signature research, but it already faded from $48,764
  to ~$46,811 — no broad recovery yet.
- FOMC decision 9 Dec: a 25bp hike is priced ~97-98% (Polymarket/Kalshi),
  taking the target range to 4.00-4.25%, with new 2027 dot projections.
  The hike itself is fully priced; the risk is hawkish dots, which
  would hit risk assets into tomorrow.

Thesis: the bounce is fragile and the catalyst that matters tomorrow is
hawkish Fed dots, so BTC gives back the bounce and breaks the Dec 7 low
toward $45,000. Invalidated only if BTC reclaims the bounce high $48,800.
"""

import os

CALL = (
    "Tomorrow BTC falls to $45,000: the Fed's near-certain 25bp hike on "
    "Dec 9 lands with hawkish 2027 dots, crushing the fragile post-quantum "
    "bounce from $47,600. Invalidated if BTC reclaims $48,800."
)


def main() -> None:
    text = CALL
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of 1-400"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert text.count(".") >= 1, "entry must contain at least one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
