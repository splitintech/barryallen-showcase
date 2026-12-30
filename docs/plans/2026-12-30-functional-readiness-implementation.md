# barryallen-showcase implementation and acceptance plan

30 December 2026 · Implementation and acceptance record · [Functional readiness audit](https://github.com/splitintech/barryallen-showcase/blob/a918d1b7b8dabe72b86aeacce971d061485640a3/docs/audits/2026-12-30-functional-readiness.md) · [Planning baseline](https://github.com/splitintech/barryallen-showcase/commit/a918d1b7b8dabe72b86aeacce971d061485640a3).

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
| 2. Exercise playback | The 26.57-second H.264 mobile walkthrough contains one 1040 × 920 video stream. The animated poster is 832 × 736 with 69 frames. Desktop Chrome 159 played the release through its final frame. Hosted Safari 18.5 on an iPhone simulator also played the same validated file to completion. Device hardware and camera capture have separate operator acceptance. |
| 3. Explain the integration boundary | The receipt and history captions identify the simulated request, the institution’s decision and funds availability. An evaluating team can reach the public SplitIn contact form to request private integration access. |
| 4. Retain a repeatable check | The [release workflow](../../.github/workflows/showcase.yml) validates README links and anonymous downloads, decodes media, and exercises playback on desktop and mobile. The previous `mobile-demo-v0.1.1` MP4 and WebP were still publicly retrievable with verified digests. |

To repeat the signed-out check, run `python3 scripts/check_release.py --published --also-check-tag mobile-demo-v0.1.1 --output /tmp/barryallen-showcase-media` from the checkout. Use a new output directory for each candidate. The workflow records browser identity, decoded dimensions and sampled presentation times at the start, middle and end.

### Independent public journey acceptance

The signed-out Chrome 159 check on 30 December reached the [public GitHub README](https://github.com/splitintech/barryallen-showcase) with HTTP 200. Its exact `mobile-demo-v0.1.2` release poster decoded at **832 × 736**, and the rendered page visibly showed the animated capture/review interface. The still below it decoded at **1152 × 738**. The release poster renders successfully without a replacement asset or a new release. The [candidate branch README](https://github.com/splitintech/barryallen-showcase/tree/implement/functional-readiness-first-five) independently rendered the same 832 × 736 poster and exposed the intended contact and engineering-player links before merge.

The [public contact form](https://www.splitin.net/contact#contact-form) returned HTTP 200 and exposed the name, email and message fields and the submit control without an account. This check did **not** submit an enquiry; message delivery and the receiving team's response remain outside this public viewing acceptance.

The [separate engineering overview](https://www.splitin.net/engineering/open-internal-tools/barryallen#start) returned HTTP 200 and decoded its **36-second, 1920 × 1080** film in signed-out Chrome. The player intentionally loops while the page animation is enabled. Distinct decoded frames were observed at **0.1113**, **8.3462**, **16.5798**, **24.8144** and **33.0468 seconds**, followed by playback on the next loop, with no media error. This film is distinct from the **26.566667-second, 1040 × 920** release walkthrough; the README labels both destinations accordingly.

The [hosted Linux job](https://github.com/splitintech/barryallen-showcase/actions/runs/52828862421/job/163533162402) passed against implementation commit `5dac66fd6eac474f17aa20a73dcb5a84a6b0822e` (PR merge ref `e064736236eaa5df9ba63e58555c1a6ff946109b`). Chrome 159 decoded the release poster at width 832, sampled distinct frames at **0.0694 s**, **9.3538 s** and **22.635 s**, and reported the `ended` event after the complete **26.566667 s** video. Anonymous downloads matched the release SHA-256 digests:

- MP4: `73cd124c34e52775499f44a387aa8ea623a4e945f1c14ef256b95e413d4bd97f`.
- WebP: `d10aaa072c750c2fc86fbb96dbce88c62fca8959e0ec12404cead1ea8f33008e`.

The [hosted iPhone Safari job](https://github.com/splitintech/barryallen-showcase/actions/runs/52828862421/job/163533163063) passed at **20:08:53 UTC**, using Safari **18.5** on an iPhone simulator running iOS **18.5**, against the same implementation commit and merge ref. Safari decoded the release at **1040 × 920**, decoded the poster at width **832**, sampled distinct frames at **0.2561 s**, **9.4422 s** and **22.7426 s**, and reported completed playback at **26.567 s**. The hosted runner booted and migrated its available simulator normally; no workstation simulator or device configuration was changed. Both hosted jobs passed without a code repair or release recreation.

**Acceptance boundary.** These results complete the public viewing, download and integration-direction checks in this plan. They verify a synthetic recording on desktop Chrome and simulator Safari, plus the public enquiry route. Physical-device capture, institution access, real deposits, settlement and funds availability retain their separately qualified private acceptance.

The final documentation check encountered a GitHub-hosted macOS arm64 capacity cancellation before a runner started. The release workflow now selects the standard macOS 15 Intel pool on its first attempt and the standard Apple Silicon pool on a retry. Both paths boot an iPhone simulator and execute the same Safari playback and release integrity checks. [Runner capacity receipt](https://github.com/splitintech/barryallen-showcase/actions/runs/52830933221/attempts/1) · [GitHub runner profiles](https://docs.github.com/en/actions/reference/runners/github-hosted-runners#standard-github-hosted-runners-for-public-repositories)
