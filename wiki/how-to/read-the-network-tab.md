---
title: Read the network tab
summary: Open Chrome DevTools, filter to Fetch/XHR, and find the six parts of a request and reply, on this site, Groq and ChatGPT. Lecture 4.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Read the network tab

Every request your browser sends is written down in the Network tab, and it shows all six parts: address, action, key, package, code and reply package. [Network tab](../../raw/lectures/lecture-04-network-tab.md)

## Open it

1. Open DevTools: right click, then Inspect, or `F12` or `Ctrl`+`Shift`+`I` (Mac: `Cmd`+`Option`+`I`). [Network tab, 01](../../raw/lectures/lecture-04-network-tab.md#01-open-it)
2. Click the Network tab. [Network tab, 01](../../raw/lectures/lecture-04-network-tab.md#01-open-it)
3. Filter to Fetch/XHR, the requests a page sends by itself after it has loaded. [Network tab, 01](../../raw/lectures/lecture-04-network-tab.md#01-open-it)
4. Clear the list with the circle with a line through it. [Network tab, 01](../../raw/lectures/lecture-04-network-tab.md#01-open-it)
5. Cause one request, then click it: the tabs are Headers, Payload, Preview, Response. [Network tab, 01](../../raw/lectures/lecture-04-network-tab.md#01-open-it)
6. Keep DevTools open while you work; it only records what happens while it is open. [Network tab, 01](../../raw/lectures/lecture-04-network-tab.md#01-open-it)

## Where each part is

- Address: Headers, Request URL. [Network tab, 02](../../raw/lectures/lecture-04-network-tab.md#02-part-1-this-sites-own-requests)
- Action: Headers, Request Method. [Network tab, 02](../../raw/lectures/lecture-04-network-tab.md#02-part-1-this-sites-own-requests)
- Key: Request Headers, `authorization`. [Network tab, 02](../../raw/lectures/lecture-04-network-tab.md#02-part-1-this-sites-own-requests)
- Package: `content-type`, then Payload. [Network tab, 02](../../raw/lectures/lecture-04-network-tab.md#02-part-1-this-sites-own-requests)
- Code: Headers, Status Code. Reply package: Response. [Network tab, 02](../../raw/lectures/lecture-04-network-tab.md#02-part-1-this-sites-own-requests)

## Three requests to read

- Aarav's service (step 4): a row named `diagnoses`, POST, 201; the reply echoes what it read under `you_sent`. [Network tab, 02](../../raw/lectures/lecture-04-network-tab.md#02-part-1-this-sites-own-requests)
- Groq (step 8): `models` is a Read, then `completions` is a POST with 200; the text is at `choices[0].message.content`. Your key is in plain text there. [Network tab, 03](../../raw/lectures/lecture-04-network-tab.md#03-part-2-your-own-groq-request)
- ChatGPT, logged in: send "hi" and find the request named `conversation`; its method is POST, a Create. [Network tab, 05](../../raw/lectures/lecture-04-network-tab.md#05-part-4-a-real-product-chatgpt)
- ChatGPT's reply is `text/event-stream`: many small packages as the model writes, which is why words appear one by one. [Network tab, 05](../../raw/lectures/lecture-04-network-tab.md#the-reply-arrives-in-pieces)

## Never

- Never expand, copy or paste the `authorization` and `cookie` headers: together they are your login. [Network tab, 05](../../raw/lectures/lecture-04-network-tab.md#find-each-part)

See also: [Request](../concepts/request.md), [Keep your Groq key safe](keep-your-groq-key-safe.md), [Lecture 4](../lectures/lecture-04.md)
