---
title: Deploy a FastAPI app to Vercel
summary: Lecture 7 steps to deploy a FastAPI route to Vercel, set GROQ_API_KEY, test with httpie, and read 404, 500, 401 and 200.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Deploy a FastAPI app to Vercel

The steps Lecture 7 used to put `/api/diagnose` on a live `vercel.app` URL with the key on the server. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)

## Steps

1. Install and log in: `npm i -g vercel`, then `vercel login`, same account as the dashboard. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
2. Open a new terminal inside the step folder. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
3. Run `vercel`: new project, a name, accept the FastAPI it detects. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
4. Run `vercel --prod` for the production URL. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
5. Test from httpie.io/app: POST, your URL with `/api/diagnose`, body with a `workflow` field. The field name must match `WorkflowIn` exactly. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
6. Add the key: Project, Settings, Environment Variables, name it `GROQ_API_KEY`, paste the value, save, redeploy. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
7. Point Gradio at it: `API_URL=https://<your-app>.vercel.app/api/diagnose python 04-gradio-client/app.py`. [Lecture 7 notes, 09](../../raw/lectures/lecture-07-notes.md#09-step-04--gradio-becomes-a-client-tonight)

## Read what came back

- 404: wrong address. Add `/api/diagnose`. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- 500: the server failed because the key is not on that machine. Read the Logs tab, then add the env var. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- 401 from Groq: your server reached Groq without a key. Same fix. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- 200 with a plan: done. Share the URL. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)

## Watch out

- You cannot type on Vercel's machine, so no `export`. The dashboard is the only way in. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- Never hardcode the key to make the 500 go away. [Lecture 7 notes, 08](../../raw/lectures/lecture-07-notes.md#08-deploy-and-read-the-status-codes)
- Predict the status before every call, and log every error. [Practice set, 04](../../raw/practice/lecture-07-practice-set.md#04-your-error-log)

See also: [Deploy](../concepts/deploy.md), [FastAPI](../concepts/fastapi.md), [Lecture 7](../lectures/lecture-07.md)
