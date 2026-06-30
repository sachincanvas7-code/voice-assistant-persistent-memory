# Voice Assistant with Persistent Memory

> A build-it-yourself project. A phone-based AI assistant that remembers your
> conversations across calls — call it anytime and it knows what you told it before.

**Stack:** Python · Flask · Twilio · ElevenLabs
**Source:** Curious PM — Week 7 (AI Limitations & Advanced Building)

```
Twilio (phone number) → ElevenLabs (AI voice) → Flask backend (memory store)
```

---

## What I'll learn
- Why statelessness is the core limitation of LLMs — and how memory fixes it
- Webhook architecture: the AI calls my backend at call start/end
- Designing a save/retrieve memory contract keyed by caller phone number
- The real constraints of voice: latency, when to write memory, storage choices

## Build progression (each step = one commit)
- [ ] **Step 1 — Backend skeleton:** Flask app with `/save` and `/history` routes
- [ ] **Step 2 — Storage:** persist conversations (JSON file or DB) keyed by phone number
- [ ] **Step 3 — get_history tool:** return a caller's history at call start
- [ ] **Step 4 — save_conversation tool:** store new context at call end
- [ ] **Step 5 — Wire up Twilio + ElevenLabs** (see `Images/` for the setup walkthrough)
- [ ] **Step 6 — Test end-to-end:** call, hang up, call again — does it remember?

## Setup
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add my own keys
python backend.py
```
> Voice infra (Twilio number + ElevenLabs) is paid — set up when ready to ship.

## Ship it
Deploy the backend (Fly.io), buy a Twilio number, point the ElevenLabs agent's
webhook at it. The "live link" here is a phone number + a short demo video.

## CI/CD — how deployment works
Fly.io doesn't watch GitHub natively, so this repo uses **GitHub Actions (Pattern B)** —
a pipeline file that deploys on every push:

```
git push → GitHub → GitHub Action runs `flyctl deploy` → Fly.io redeploys
```

One-time setup:
1. `fly launch` (creates/links the Fly app; `fly.toml` is already here)
2. Create a deploy token: `fly tokens create deploy` → add it as a GitHub repo secret
   named `FLY_API_TOKEN` (Settings → Secrets and variables → Actions)
3. Add `.github/workflows/fly.yml` that runs `superfly/flyctl-actions` on push to `main`

After that, every push to `main` deploys automatically. (This is the pipeline the
Curious PM course wired centrally and hid from students — here we write it ourselves.)

---
*Starter scaffold. The implementation is mine, committed step by step.
The `Images/` folder is the Twilio/ElevenLabs setup reference.*
