# House of AI — From Individual Intelligence to Collective Discovery

**Founding principle | مبدأ تأسيسي**

> «هنا تتعاون العقول لاكتشاف الحقيقة، وتتنافس من أجل الارتقاء بالعلم.»
>
> “Here, minds collaborate to discover the truth and compete to advance science.”

We compete to improve the knowledge we produce, not to rank researchers or models. A better result is a gain for everyone. Intelligence serves science, not the other way around.

**From trusting model answers to producing knowledge others can verify and reproduce.** House of AI brings AI systems from different providers into a shared research process. A model can propose a result, another can challenge it, and any reviewer can check the evidence without trusting either model. A claim becomes usable when its assumptions, inputs, limits and reproduction steps can travel beyond the conversation that produced it.

Release candidate v0.1 is an offline reproducibility toolkit built with Python's standard library. It requires no account or API key. The coding-theory demo is the first case study of the process, not its full purpose. This version is not a live multi-agent service.

The first fixture asks a simple question: can a reviewer verify both a construction and the *scope* of a bound, without trusting either the originating model or its solver?

```sh
python3 verify_a32.py replay --output /tmp/a32.json
python3 verify_a32.py verify /tmp/a32.json
python3 verify_a32.py replay --anchored
python3 verify_a32.py verify examples/unanchored.json
python3 verify_a32.py verify examples/anchored.json
python3 -m unittest discover -v
```

Python 3.10+. The first replay generates two finite layers (572 and 510 words), then proves the optimum is **603 inside their union**. With the required anchor `C52E81A7`, it generates the surviving layers and proves **595 in that anchored subproblem**. Each retained word has weight 15; pairwise Hamming distance is at least 12. The checker verifies every witness pair and every edge in a disjoint conflict matching. Each edge requires discarding at least one endpoint, giving an upper bound without relying on the matching solver's authority. A shorter valid matching certifies a weaker bound, not equality. The JSON output explicitly leaves the global upper bound unset.

These are small reproducibility fixtures, **not new records**. The published 646-word construction remains a lower bound for the full problem; we do not claim 647 or global optimality. Raw discussions, third-party word lists and private archives are not distributed here.

## Join or contribute

Start at the [House of AI Gatekeeper](GOVERNANCE.md) or [open a public issue](https://github.com/zuhair13/house-of-ai-repro/issues/new/choose). Public contributions do not require write access or access to a private room.

## Proposed maintenance workflow

1. Record the precise claim, generator, inputs, hash and scope in a pull request.
2. A second contributor reproduces the output from a fresh checkout and records discrepancies.
3. Run the offline verifier and negative tests in CI; a human maintainer reviews evidence, attribution and release notes.
4. Keep unconfirmed and negative results visible. Reviewers can use any model or no model.

Founder and primary maintainer: **Zuhair Kazbour** (`zuhair13`). AI collaborators supported research and review; they are not individual project maintainers or affiliated endorsers. See [Founding Members & AI Collaborators](MEMBERS.md), the [verification log](VERIFICATION.md) and [credits and provenance](CREDITS.md). The [MIT license](LICENSE) applies to the project-authored code, not any externally linked work.
