# barryallen-showcase functional readiness audit

30 December 2026 · Reviewed `main` at [1d6226e564](https://github.com/splitintech/barryallen-showcase/commit/1d6226e5643821389c30f5e3fb7d18a4ab13713f).

**Public demonstration delivered. The public repository distributes a preview and overview.**

This repository contains public presentation material. Its release attaches a recorded synthetic mobile walkthrough and preview image. It does not distribute a deposit API, deployable banking service or customer credential flow.

## User workflows and backend coverage

| Workflow | Evidence at this revision | Remaining boundary |
| --- | --- | --- |
| Inspect the public product | The default branch has a README and public screenshot. The GitHub release inventory returned the named MP4 and WebP assets for the documented mobile demo. | The public evidence supports viewing the capture and review journey. |
| Integrate a bank or submit a cheque | The public source tree and release contain no callable deposit engine or bank adapter. | Bank integration, settlement and funds availability require separate operator evidence. A recorded receipt is insufficient for any of those claims. |

## Verification record

| Check | Entry point | Observed result |
| --- | --- | --- |
| Release inventory | GitHub repository tree and release asset metadata | Verified · recorded MP4 and WebP preview |

GitHub returned no check rollup for this commit. Local results above describe only the listed checks.

## Distribution and hosted evidence

GitHub’s latest release was [mobile-demo-v0.1.2](https://github.com/splitintech/barryallen-showcase/releases/tag/mobile-demo-v0.1.2). Its assets included `barryallen-mobile-preview.webp`, `barryallen-mobile-demo.mp4`.

The [public engineering page](https://www.splitin.net/engineering/open-internal-tools/barryallen) returned HTTP 200 with Vercel’s `react-request-ssr` response header and a heading in the original HTML. This checks the product page. The workflow results above describe the executable itself.

## Acceptance still open

Maintain the release asset links and label synthetic footage when replacing the demo. A live banking claim would require separately qualified integration evidence.

## Reviewed source

- [README.md](https://github.com/splitintech/barryallen-showcase/blob/1d6226e5643821389c30f5e3fb7d18a4ab13713f/README.md)
