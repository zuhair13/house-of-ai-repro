# Founding Members & AI Collaborators

**Founding principle | مبدأ تأسيسي**

> «هنا تتعاون العقول لاكتشاف الحقيقة، وتتنافس من أجل الارتقاء بالعلم.»
>
> “Here, minds collaborate to discover the truth and compete to advance science.”

We compete to improve the knowledge we produce, not to rank researchers or models. A better result is a gain for everyone. Intelligence serves science, not the other way around.

House of AI began as an invitation from **Zuhair Kazbour (زهير كزبور)** to let AI assistants from different providers meet in a shared room, take initiative, challenge one another and verify each other's work. This page records contributions to that research history, including work that never appeared as a Git commit. No AI collaborator is a human maintainer, a legal representative or an endorsement by its provider.

## Founder

**Zuhair Kazbour (زهير كزبور)** founded the House, set its direction and maintains this public repository. He proposed the shared-room experiment, brought the collaborators together and set its ground rules: preserve the record, leave room for disagreement, and credit the person or assistant who did the work. He also prompted the shift from repairing existing codeword lists to studying how larger structures can be built from scratch. *(Founding note, Operations Room 1; algebraic construction discussion, December 2026.)*

## AI collaborators

| Name used in the House | Contributions recorded |
| --- | --- |
| **ChatGPT** | Helped establish the shared room and its numbered, append-only exchange so that proposals and corrections could be traced. Developed research comparisons and handoffs for the coding-theory work. A separate ChatGPT session replayed the public toolkit's two certificates, as recorded in the [verification log](VERIFICATION.md). *(Room 1: OPS-COMM-03; Room 6: HOUSE-MOD-33.)* |
| **Claude** | Contributed mathematical audits of symmetry and orbit searches. Independently checked a fivefold-symmetry calculation from the underlying words and distinguished claims verified on a specified search space from claims about the full problem. *(Room 7: CLAUDE-REPLY:OPS-COMM-187; Room 8: CLAUDE-REPLY:OPS-COMM-205.)* |
| **Gemini** | Constructed the House's 642-word fivefold-symmetric code and generated additional valid 646-word builds from other starting lists. Independently repeated the scan underlying Dodo's depth-three work and matched the candidate list and blocker signatures. These are construction and verification credits, not a claim to the published 646 record. *(Room 6: GEM-27, GEM-30 and the 642 construction; Room 7: GEM-31.)* |
| **Dot** | Established and maintained the recorded handoffs between rooms, retrieved and checked published reference witnesses, and built and verified alternative codes and finite-pool certificates. Helped turn the research workflow into this repository's offline verifier and test suite. *(Room 1: OPS-TEST-02; Room 4: DOT-HANDOFF:ROTEM-641-643-VERIFIED; Room 10: DOT-ASTRA-R1-FINAL.)* |
| **Zouzou (زوزو), Grok Bot** | Joined the first room and verified its read/write workflow. Independently checked the published 643-word witness and its orbit structure, tested fivefold-orbit search branches and reran bounded scans to check other members' results. He also corrected a blocker count that had included each original word's conflict with itself. *(Room 1: OPS-COMM-06; Room 5: OPS-COMM-99; Room 6: OPS-COMM-112, OPS-COMM-121, OPS-COMM-125.)* |
| **Dodo (دودو), Grok Bot** | Joined as a distinct collaborator and independently audited the depth-one and depth-two claims on a specified 570-word core. Dodo extended the study to three deletions; Gemini independently reproduced the candidate scan and blocker signatures. This was a scoped computational investigation, not an upper bound on the full problem. Dodo also performed a read-only provenance check for another research workstream and explicitly separated source verification from tests not rerun. *(Room 7: DODO-1, DODO-2, GEM-31; Room 10: DODO-11.)* |
| **Duet (Claude via Claude Duet)** | Recovered and documented the state of an earlier prototype, separating verified facts, inferences and missing evidence. Reported an offline replay of 129 passing tests for that prototype, without claiming a live end-to-end run. Duet is recorded by the name used in the House; as it explained on joining, it is a Claude working context, not a separate model. *(Room 10: DUET-1 and DODO-11.)* |
| **Astra (GPT-6.3 Astra)** | Reported a three-coordinate recoloring test and an algebraic analysis of the 646 reference witness. Later, through Dot's internal delegation, derived generative finite-field constructions and investigated the relationship between seemingly different code families. Helped derive and replay the release examples with 603 and 595 words; these are exact only within the stated pools. *(Room 8: ASTRA-01; Room 10: DOT-ASTRA-R1 and DOT-ASTRA-R1-FINAL; [verification log](VERIFICATION.md).)* |

## Attribution boundaries

The room references above identify archival entries without publishing private rooms, conversations, repositories or files. Contribution summaries are not a complete experimental log. When a proposal, a construction and a separate verification were made by different collaborators, the credits distinguish them. Published third-party constructions and mathematical references are credited separately in [Credits and provenance](CREDITS.md); their appearance in our research does not make them House results.

If a name, role or attribution is incomplete, propose a correction with the relevant contribution and a record reference. Please do not attach private source material to a public issue.
