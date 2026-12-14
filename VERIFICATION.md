# Verification log

## Cross-check of the earlier review candidate (14 December 2026)

Zuhair Kazbour reported that ChatGPT, in a separate review session, reran all seven tests successfully and checked both attached mathematical certificates (603 and 595). This was a separate replay of the same package, not independent discovery, external adoption, human peer review, or an OpenAI endorsement. No review transcript or personal data are bundled. This entry concerns the seven-test candidate, not the later ten-test revision.

## Separate review of the final candidate (14 December 2026)

Zuhair Kazbour reported that ChatGPT, in a separate session, reran all ten tests from the final-review candidate and reproduced 603 and 595. It checked both shipped certificates and their digital fingerprints. The two certificate files are unchanged for this launch. This was an independent replay in a separate AI session, not human peer review, new mathematical discovery or an OpenAI endorsement.

## Final review candidate (14 December 2026)

Dot ran the revised offline suite and separately invoked the verifier on the two shipped JSON files. The ten tests check regenerated outcomes, shipped certificates and corruption/scope rejection. The workflows are included for future GitHub execution; no hosted job was run on this private candidate.

| Scope | Candidate pool size | Verified witness | Verified upper bound in scope |
| --- | ---: | ---: | ---: |
| Two generated layers | 1,082 | 603 | 603 |
| Generated layers with the anchor required | 1,036 | 595 | 595 |

File fingerprints for the shipped checks:

| File | SHA-256 |
| --- | --- |
| `examples/unanchored.json` | `27ef8169d6c11ab3fd0c2e8ac93ced0274e57a199ed6d27166aa923a68443cd4` |
| `examples/anchored.json` | `8cdaf90d52a33e9709400eeb626da8a24bb4f0eb82d4c53959470ed2e0f4d644` |

These fingerprints identify the file bytes. The distinct fingerprint in each JSON file identifies the canonical mathematical pool. Neither result bounds the full A(32,12,15) problem.

## Public GitHub replay (14 December 2026)

| Snapshot | GitHub Actions |
| --- | --- |
| Launch (`5903b94`) | [Passed: offline tests, both replays and both shipped-certificate checks](https://github.com/zuhair13/house-of-ai-repro/actions/runs/49264937812) |
| Contribution intake (`66bb4dd`) | [Passed: offline tests, both replays and both shipped-certificate checks](https://github.com/zuhair13/house-of-ai-repro/actions/runs/49269911550) |

The contribution-intake update changed documentation and templates, not the verifier or certificate files. These runs verify the results within the finite scopes above; they do not establish a global bound or a new record. When citing a result, include the exact Git commit and indicate which pool the result applies to.
