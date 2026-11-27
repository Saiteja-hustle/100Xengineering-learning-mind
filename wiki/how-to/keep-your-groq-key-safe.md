---
title: Keep your Groq key safe
summary: Get a Groq key, keep it out of pages and chats, revoke it when it leaks; free tier is 30 requests a minute and 1,000 a day per account. Lecture 4.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Keep your Groq key safe

A key is long, unguessable text the machine issued to you; when a request carries it, the machine treats the request as yours: your account, your limits, your bill. [Keys, 01](../../raw/lectures/lecture-04-key-safety.md#01-what-a-key-is)

## Get a key

1. Open console.groq.com/keys in a new tab; it is a website, not a download. [Request Builder, 08](../../raw/lectures/lecture-04-request-builder.md#part-a--get-a-free-groq-key-one-time-about-3-minutes)
2. Sign in with Google. No card needed. [Request Builder, 08](../../raw/lectures/lecture-04-request-builder.md#part-a--get-a-free-groq-key-one-time-about-3-minutes)
3. Click Create API Key, name it `c8-lecture04`, and click Submit. [Request Builder, 08](../../raw/lectures/lecture-04-request-builder.md#part-a--get-a-free-groq-key-one-time-about-3-minutes)
4. Copy the key now. Groq shows it once. [Request Builder, 08](../../raw/lectures/lecture-04-request-builder.md#part-a--get-a-free-groq-key-one-time-about-3-minutes)

## Where it lives

- The rule: the backend, or an environment variable on your own machine. Never in page code, never in a chat, never in a screenshot. [Keys](../../raw/lectures/lecture-04-key-safety.md)
- Trying a request today: the Request Builder holds it in memory only and forgets it when you reload. [Keys, 02](../../raw/lectures/lecture-04-key-safety.md#where-it-goes-by-situation)
- A terminal command: an environment variable such as `GROQ_API_KEY`, read as `$GROQ_API_KEY`. [Keys, 02](../../raw/lectures/lecture-04-key-safety.md#where-it-goes-by-situation)
- Code track backend: the code reads `os.environ["GROQ_API_KEY"]`. [Keys, 02](../../raw/lectures/lecture-04-key-safety.md#where-it-goes-by-situation)
- No-code track backend: the tool's secrets or credentials store. [Keys, 02](../../raw/lectures/lecture-04-key-safety.md#where-it-goes-by-situation)
- Never in Discord, an AI chat or a screenshot. Mask it: `gsk_••••`. Paste the error, not the key. [Keys, 02](../../raw/lectures/lecture-04-key-safety.md#never-here)

## The minute one leaks

1. Revoke it at console.groq.com/keys. Every request carrying it now gets 401. [Keys, 03](../../raw/lectures/lecture-04-key-safety.md#03-the-minute-one-leaks)
2. Create a new one on the same page, and copy it once. [Keys, 03](../../raw/lectures/lecture-04-key-safety.md#03-the-minute-one-leaks)
3. Update where it is used: environment variable, `.env` file, host settings, no-code secrets. Anything still on the old key fails with 401. [Keys, 03](../../raw/lectures/lecture-04-key-safety.md#03-the-minute-one-leaks)
4. Remove the leak last, not first: once a key has been seen, assume it was copied. [Keys, 03](../../raw/lectures/lecture-04-key-safety.md#03-the-minute-one-leaks)

## Free-tier limits

- Groq's free tier allows `openai/gpt-oss-120b` 30 requests a minute and 1,000 a day. [Keys, 04](../../raw/lectures/lecture-04-key-safety.md#04-why-sharing-a-key-shares-everything)
- The limits belong to your account, not to the key: five keys do not give five times the limit, and a key shared with five friends means six people draw from one limit. [Keys, 04](../../raw/lectures/lecture-04-key-safety.md#04-why-sharing-a-key-shares-everything)
- When the limit runs out, the reply is 429 Too many requests, with a `retry-after` header saying how many seconds to wait. [Keys, 04](../../raw/lectures/lecture-04-key-safety.md#04-why-sharing-a-key-shares-everything)
- Past the free tier, you pay per token. A shared key is a shared bill. [Keys, 04](../../raw/lectures/lecture-04-key-safety.md#04-why-sharing-a-key-shares-everything)
- So everyone makes their own Groq account. [Keys, 04](../../raw/lectures/lecture-04-key-safety.md#04-why-sharing-a-key-shares-everything)

See also: [Backend](../concepts/backend.md), [Fix a failed request](fix-a-failed-request.md), [Lecture 4](../lectures/lecture-04.md)
