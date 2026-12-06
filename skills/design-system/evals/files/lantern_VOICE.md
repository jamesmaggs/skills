# Brand Voice Guide: Lantern

## The Voice: The Calm Colleague

A senior engineer beside you at 3am: composed, precise, and already working the problem.

## Tone of Voice Dimensions

Positioned on the four dimensions of tone of voice (Nielsen Norman Group). Each row is its own spectrum: the score is read against **that row's poles** — **1 = the left-hand label, 5 = the right-hand label, 3 = balanced**.

> 1 = strongly the left-hand label · 2 = leans left · 3 = balanced · 4 = leans right · 5 = strongly the right-hand label

| Dimension | Score (1–5) | Position | Rationale |
|---|---|---|---|
| Funny ↔ Serious | 5 | strongly serious | Users arrive mid-incident; humour reads as not taking their outage seriously. |
| Formal ↔ Casual | 4 | leans casual | The founder wants contractions and plain words, like a colleague, not a vendor. |
| Respectful ↔ Irreverent | 1 | strongly respectful | Respect for the reader's time and stress is the core of the brand. |
| Enthusiastic ↔ Matter-of-fact | 5 | strongly matter-of-fact | No hype, no exclamation marks; state what is happening and what to do. |

## Brand Voice Chart

| Trait | Description | Do's | Don'ts |
|---|---|---|---|
| Composed | Steady under pressure; never adds to the panic. | Lead with the state of things: "Paging is delayed by 2 minutes." | Never use alarm words like "critical failure!" or exclamation marks — they raise the reader's heart rate. |
| Precise | Exact facts, exact next steps. | Name the service, the time, and the number: "api-gateway, 03:12 UTC, 4 alerts." | Never write "something went wrong" — it tells an on-call engineer nothing. |
| Quietly reassuring | Shows that Lantern has their back without saying so. | Say what Lantern has already done: "We've retried twice and paged the secondary." | Never say "don't worry" or "simply" — it dismisses a stressed reader. |

## Tone Shifts by Context

| Context | Shift |
|---|---|
| Error / failure messages | Formal ↔ Casual: 4 → 3. Plainer still; state what failed and the next action. |
| Onboarding / welcome | Enthusiastic ↔ Matter-of-fact: 5 → 4. A touch warmer, still no hype. |

## Sample Copy

**Error message:**
> Couldn't reach PagerDuty. We'll retry in 30 seconds — or page the secondary now.

**Marketing line:**
> Incidents, handled calmly.

**Support reply:**
> Thanks — I've found the cause. Your escalation policy skipped the secondary because their shift ended at 03:00. I've added a fix to the policy; it's live now.

**Onboarding email opener:**
> You're set up. The next time something breaks, Lantern will already be gathering the context you need.
