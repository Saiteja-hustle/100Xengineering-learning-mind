---
title: Call an LLM with requests.post
summary: Lecture 5's five steps: test the Groq endpoint in httpie.io/app, then replace the Gradio echo with a raw requests.post, then verify.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Call an LLM with requests.post

The Lecture 5 practice set connects a Gradio app to an LLM with a raw `requests.post`. [Practice set](../../raw/practice/lecture-05-practice-set.md#building-apis)

## Steps

1. Get a Groq key at console.groq.com/keys. [Lecture 5 notes, 04](../../raw/lectures/lecture-05-notes.md#04-filling-the-process-with-one-line)
2. Run your Lecture 3 Gradio chat and confirm it returns your input unchanged. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)
3. In httpie.io/app, send a POST to `https://api.groq.com/openai/v1/chat/completions` with your key and a body naming `openai/gpt-oss-20b`. Write the status code you expect first. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)
4. Send the key as `Authorization: Bearer <key>`. [Practice set, 03](../../raw/practice/lecture-05-practice-set.md#03-the-raw-request-live)
5. Write one prompt and send it with your user's real input in the browser first. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)
6. Set the key in the terminal: `export GROQ_API_KEY=...`. [Lecture 5 notes, 13](../../raw/lectures/lecture-05-notes.md#13-ripping-off-the-cushion-requestspost)
7. In Python, replace the echo with `requests.post`, using the same address, action, key and package. Return only the content field. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)
8. If `import requests` fails, run `pip install requests`. [Lecture 5 notes, 13](../../raw/lectures/lecture-05-notes.md#13-ripping-off-the-cushion-requestspost)
9. Run your golden input, compare with your golden output, change the prompt once, run again. [Practice set, 02](../../raw/practice/lecture-05-practice-set.md#02-the-five-steps-0-of-5-ready)

## The four questions for any machine

- What is the address? What is the action? Do I need a key, and how do I get it? What package does it expect? [Lecture 5 notes, 15](../../raw/lectures/lecture-05-notes.md#15-any-machine-four-lines)

See also: [Lecture 5](../lectures/lecture-05.md), [Fix a failed LLM API request](fix-a-failed-llm-api-request.md), [Endpoint](../concepts/endpoint.md)
