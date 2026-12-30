<h1 align="center">BarryAllen</h1>

<p align="center"><strong>Cheque intelligence for mobile deposits</strong><br>Built by SplitIn Tech</p>

<p align="center">Photograph a cheque, check what the app read, and track what happens after you submit it.</p>

<p align="center">
  <a href="https://github.com/splitintech/barryallen-showcase/releases/download/mobile-demo-v0.1.2/barryallen-mobile-demo.mp4">
    <img src="https://github.com/splitintech/barryallen-showcase/releases/download/mobile-demo-v0.1.2/barryallen-mobile-preview.webp"
      width="860" alt="Animated walkthrough of BarryAllen’s mobile cheque capture, verification, confirmation, receipt and history.">
  </a>
</p>

<p align="center">
  <a href="https://github.com/splitintech/barryallen-showcase/releases/download/mobile-demo-v0.1.2/barryallen-mobile-demo.mp4">Download the 27-second mobile walkthrough (MP4)</a> ·
  <a href="#tech-stack">Explore the tech stack</a> ·
  <a href="#how-an-app-integrates-it">See how it integrates</a>
</p>

Recorded in Playwright at **390 × 844**. The raspberry-and-plum Prism interface follows a practice **$500.00** US-dollar cheque through simulated bank processing. Open the downloaded MP4 in your browser or video player. The animated preview and MP4 come from the same [mobile-demo-v0.1.2 release](https://github.com/splitintech/barryallen-showcase/releases/tag/mobile-demo-v0.1.2).

**Follow one practice cheque from the camera to its history entry.**

![A frame from the BarryAllen mobile demo with cheque review details and correction options](docs/screenshots/overview.png)

*Still from the linked mobile walkthrough. All cheque and processing details are simulated.*

[Play the separate 36-second engineering overview](https://www.splitin.net/engineering/open-internal-tools/barryallen#start) · [Integration overview](#how-an-app-integrates-it) · [Project status](#project-status)

## What to look for in the walkthrough

- **As a customer**, follow the separate front and back captures. Find where you can replace one image without starting the entire deposit again.
- **As a designer**, pause on review. Compare the extracted details, the amount confirmation step and the options offered when something looks wrong.
- **As a product team**, follow the receipt into history. Look for the difference between the app recording a request, the bank processing it and the customer seeing the funds status.

This repository is the public showcase. You can review the flow without an account, a real cheque or a local build. The recording demonstrates the interaction design. It provides no live deposit endpoint.

## What problem does it solve?

When you deposit a cheque by phone, a cropped photo or unreadable detail can leave you guessing what to fix. After you submit it, you also need to know whether the request was saved, whether the bank has processed it, and when you can use the funds.

BarryAllen puts those steps into one flow inside the app where you already signed in. It tells you which side needs attention, shows the details worth double-checking, and gives you a receipt you can reopen later.

| Step | What you can do |
| --- | --- |
| **Capture** | Use the raised **Scan** button. The front and back are tracked separately so you can replace the affected photo. |
| **Review** | Inspect the extracted details and see which checks are matched or still need attention. Re-enter the amount before you confirm. |
| **Confirm** | Submit the practice request and reopen its simulated receipt. Its reference identifies the request recorded in the demo. |
| **Track** | Follow the simulated hold and status change in **History**. In a bank integration, the institution supplies the processing decision and funds-availability updates. |

## Tech stack

| Layer | Technology | What it does |
| --- | --- | --- |
| **Mobile experience** | React and TypeScript on mobile web, with React Native and Expo for iOS and Android | Runs the Prism capture, review, receipt and history screens. |
| **API and background jobs** | Rust, Axum and Tokio | Handles deposit requests and runs the work that can continue after you close the app. |
| **Cheque recognition** | Python, Pillow, NumPy and Tesseract | Checks image quality, straightens the cheque photo and reads visible text using optical character recognition. |
| **Deposits and ledger** | PostgreSQL | Stores deposit records and receipt references, coordinates retries and records accounting events. |
| **App integration** | TypeScript SDK, OpenAPI and signed webhooks | Gives host apps a typed way to start a deposit flow and receive status updates. |
| **Local testing and demo** | Docker Compose and Playwright | Runs the simulated workflow and records the mobile interface you see above. |

Recognition turns the two photos into information the customer can review. The engine then applies the deposit policy and checks signed verification results when required. A separate settlement workflow follows provider updates, so the app can report funds availability as the bank state changes.

## How an app integrates it

These steps describe the private integration. Teams evaluating an authorised pilot can request access through [SplitIn’s contact form](https://www.splitin.net/contact#contact-form). Include your organisation and intended use. Keep cheque photos, account numbers and credentials out of the enquiry.

1. **Use the app’s existing sign-in.** The host backend establishes who the customer is and which account they can use.
2. **Open the deposit feature.** The app embeds Prism Web or Prism Native, or uses the typed client with its own interface. The host keeps its customer database and the engine keeps its deposit records.
3. **Show status in the host app.** Signed updates let the app show the latest bank and funds status alongside the customer’s other activity.

## Why BarryAllen?

In *Catch Me If You Can*, Frank Abagnale uses the alias **Barry Allen**. Carl Hanratty recognizes the name as The Flash’s alter ego. For a cheque engine, the reference fits the moment when a detail is checked against something independent and starts to tell you more. [The Henry Ford on the film reference](https://www.thehenryford.org/documents/default-source/default-document-library/june-dec18mag_.pdf#page=36)

## Project status

This public repository contains the product overview and Playwright demo. SplitIn Tech maintains the implementation privately. The demo uses practice data, and live deposits require bank partner approval, security and operations reviews, and qualification on the approved bank and device paths.
