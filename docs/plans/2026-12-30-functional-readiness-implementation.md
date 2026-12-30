# barryallen-showcase implementation and acceptance plan

30 December 2026 · Proposed work · [Functional readiness audit](https://github.com/splitintech/barryallen-showcase/blob/a918d1b7b8dabe72b86aeacce971d061485640a3/docs/audits/2026-12-30-functional-readiness.md) · [Planning baseline](https://github.com/splitintech/barryallen-showcase/commit/a918d1b7b8dabe72b86aeacce971d061485640a3).

**Starting point.** Public demonstration delivered. The public repository distributes a preview and overview.

**Accountable roles.** The public documentation maintainer owns viewing and download. The product owner reviews the wording of banking claims.

**Prepare before starting.** Use the public repository and its published synthetic MP4 and WebP. Keep any institution-specific implementation or customer evidence within the appropriate private environment.

## Remaining audit items

| Audited workflow | Open work recorded in the audit | Steps |
| --- | --- | --- |
| Inspect the public product | The public evidence supports viewing the capture and review journey. | 1, 2, 4 |
| Integrate a bank or submit a cheque | Bank integration, settlement and funds availability require separate operator evidence. A recorded receipt is insufficient for any of those claims. | 3, 4 |

## Implementation sequence

### 1. Check the promised public journey

Open the README from a signed-out session. Follow the poster, video and release links and record the final HTTP status, asset name, content type and displayed release tag.

**Acceptance.** A viewer can watch or download the intended synthetic walkthrough without an account or a private URL.

### 2. Exercise playback across the supported clients

Play the beginning, capture/review sequence and end on one desktop browser and a mobile browser. Confirm the poster is legible and the linked release still includes both assets. Repair a broken link or encoding in a new versioned release.

**Acceptance.** The references point to one identified release and both clients play it to completion.

### 3. Make integration boundaries explicit

Review each call to action and receipt caption. Identify what the synthetic recording demonstrates and where an authorised integrator can request separate product access. Only add an integration claim when the responsible owner can substantiate it.

**Acceptance.** A viewer can distinguish simulated confirmation, submission and funds availability. The public instructions never direct users to a nonexistent public bank API.

### 4. Retain a repeatable publication check

Add a lightweight release checklist or link/asset check that runs when the README or demo tag changes. Review redaction, synthetic labeling, public visibility and playback before switching the default README links.

**Acceptance.** A fresh signed-out check passes for the published revision, and the previous release remains available as the fallback.

## Verification

- Check the audited release inventory, then repeat with the intended candidate tag. `gh release view mobile-demo-v0.1.2 --repo splitintech/barryallen-showcase --json tagName,assets`.

## Recovery and handoff

Restore the previous known-working poster/video links if a replacement is unavailable. Keep real deposit processing and institutional acceptance in the separately owned service.

## Source and test references

- [README.md](https://github.com/splitintech/barryallen-showcase/blob/a918d1b7b8dabe72b86aeacce971d061485640a3/README.md)

## Implementation results, 30 December 2026

| Plan step | Result |
| --- | --- |
| 1. Check the public journey | Signed-out HTTP requests reached the repository, tagged release and both downloads. The current MP4 is 597,529 bytes and the WebP is 263,560 bytes. Both matched GitHub’s SHA-256 release digests. GitHub serves the MP4 as an attachment. The README now identifies the download and links the separately hosted 36-second engineering film. |
| 2. Exercise playback | The 26.57-second H.264 mobile walkthrough contains one 1040 × 920 video stream. The animated poster is 832 × 736 with 69 frames. Desktop Chrome 159 played the release through its final frame. The hosted check plays the same validated file in Safari on an iPhone simulator. Device hardware and camera capture have separate operator acceptance. |
| 3. Explain the integration boundary | The receipt and history captions identify the simulated request, the institution’s decision and funds availability. An evaluating team can reach the public SplitIn contact form to request private integration access. |
| 4. Retain a repeatable check | The [release workflow](../../.github/workflows/showcase.yml) validates README links and anonymous downloads, decodes media, and exercises playback on desktop and mobile. The previous `mobile-demo-v0.1.1` MP4 and WebP were still publicly retrievable with verified digests. |

To repeat the signed-out check, run `python3 scripts/check_release.py --published --also-check-tag mobile-demo-v0.1.1 --output /tmp/barryallen-showcase-media` from the checkout. Use a new output directory for each candidate. The workflow records browser identity, decoded dimensions and sampled presentation times at the start, middle and end.
