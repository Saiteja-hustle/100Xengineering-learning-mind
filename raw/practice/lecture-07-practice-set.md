---
title: Practice Set: Connect Backend to the Database
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/practice-set
file: c8/module-2/lecture-07-connect-backend-to-the-database/practice-set.html
lecture: 7
about: Practice set · Lecture 7 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1085
---

# Your function, live on a URL

Steps 01 to 04 of the lecture, done for your own app. The key never leaves your server.

Due before Lecture 8, Sat 17 Oct, 6 pm IST.Post in the Discord code channel.

The brief

Strip your Assignment 1 app to one function. Put it behind a FastAPI route with Pydantic at the door. Deploy it to Vercel with your key in an environment variable. Point your Gradio app at the live URL. Then write down every error you met on the way. Lecture 8 adds storage to this same URL, so finish before Saturday 6 pm.

## 01 What to Submit 0 of 5 ready

- 1. Your function, in English and in PythonThree lines of English: the input, the output, the process. Then the Python file with that function alone, run locally. Key blurred or absent.
- 2. A `/docs` screenshotFastAPI's own page for your API, showing a POST route and its input model.
- 3. Your live URL and a 200The `vercel.app` address, plus an [httpie.io/app](https://httpie.io/app) screenshot of a POST to it returning your output.
- 4. Gradio calling the live URLA screenshot of your Gradio app with a reply, and the file it runs from. One URL in it, no key anywhere.
- 5. Your error logEvery error you hit: the status code or message, what it meant, what fixed it. Use the table in section 04. Lecture 8 opens with the common ones.

No app of your own yet? Do all five for Aarav's diagnoser from [the lecture repository](https://github.com/Siddhant-Goswami/c8-db), then change the workflow to one you actually do each week.

## 02 Before You Start 0 of 5 ready

- Python runs locally and you have an IDECursor, VS Code, PyCharm. Whatever you used for Lecture 5.
- A GitHub account and one public repositoryRepository is the project. Commit is a save. Push sends the saves up. Public, or it cannot be reviewed.
- A Vercel account, and the CLI logged in`npm i -g vercel`, then `vercel login` with the same account. Hobby plan, free.
- One LLM desktop app that can see your project folder[Codex](https://openai.com/codex/), [Claude Code](https://claude.com/product/claude-code), [Hermes](https://hermes-agent.nousresearch.com/) or [OpenCode](https://opencode.ai/). One, not four. Let it install Git, the GitHub CLI and the Vercel CLI, and read the commands it runs.
- Your Groq key set in the terminalNot in a file you will share. Not on a shared screen.

Your machine

export GROQ_API_KEY=gsk_your_key_here

$env:GROQ_API_KEY="gsk_your_key_here"

## 03 The Four Steps 0 of 4 ready

- 1. Witness the leak, then strip to the functionOpen `01-leak/index.html`, click Diagnose, read the 401 in the Network tab. Then write your function in English: input, output, process. Replace the body of `02-function/diagnose.py` with it and run it from the terminal until it answers.
- 2. Put it behind an APIFill the four dials first, below. Then FastAPI: `app.post` on your address, a Pydantic model for the input, the function under it. Run `uvicorn api.index:app --reload` inside the folder, open `/docs`, and POST to it from httpie.
- 3. DeployNew terminal, `cd` into the API folder, `vercel`, then `vercel --prod`. Add `GROQ_API_KEY` under Settings, Environment Variables, exact name, then redeploy. POST to the full address, including `/api/…`.
- 4. Gradio becomes a clientYour Lecture 5 Gradio app posts to the live URL and shows one field of the reply. Delete the key and the Groq address from that file. They are on the server now.

### Step 2 · Your four dials, before any code

| Dial | Aarav's diagnoser | Yours |
| --- | --- | --- |
| action | POST | POST, for a function that makes something |
| address | `/api/diagnose` | `/api/` and a verb for your function |
| package | `{"workflow"}` in, `{"plan"}` out | Your input field in, your output field out. Text only, for now. |
| key | none on your API. Groq's key stays on the server. | Same. Your own key comes later in the module. |

### Step 3 · Test the live route

http POST https://<your-app>.vercel.app/api/diagnose workflow="I edit videos until Sunday night"

### Step 4 · Run Gradio against the live server

API_URL=https://<your-app>.vercel.app/api/diagnose python 04-gradio-client/app.py

## 04 Your Error Log

Predict the status before every call. Then write what came back. The lecture's own log, to start you off:

| Call | Predicted | Actual | Meant | Fix |
| --- | --- | --- | --- | --- |
| Leak page, Diagnose | 200 | 401 | No key in the request | The key, on the server, not here |
| `python diagnose.py` | a plan | error | Retired model name | Check the model name on the day |
| POST to the deploy URL | 200 | 404 | Wrong address, no route at `/` | Add `/api/diagnose` |
| POST to `/api/diagnose` | 200 | 500 | Server failed, key not on that machine | Logs tab, then the env var |
| POST after the env var | 200 | 200 | A plan | Share the URL |

Status code says whose fault. Message says what. Try the fix the error points to before pasting it into an LLM. Still stuck: screenshot, context, your LLM desktop app, then a support ticket.

## 05 Rules

- **One function first.** Not the UI, not storage. If it does not run from the terminal, nothing above it will.
- **Keys live in environment variables.** In the terminal on your laptop, in the dashboard on Vercel. Never in the file, never in a screenshot, never hardcoded to make a 500 go away.
- **Predict, then run.** Write the status code you expect before each call.
- **Thin API.** JSON in, JSON out. Convert to sheets or files on the user's device, not on the server.
- **Mock the LLM if you need to.** Build the deterministic path from your golden pair first. Add the model call last.
- **LLM help: terminal chores and diagnosis, yes. Writing your function, no.** Read every command it runs.
- **Public repository.** Commit after each step, push when the step works.

The key lives on the machine that spends the money.

## 06 Next: Lecture 8

Bring the live URL and your Modelling Lab tables. The server you deployed learns to remember: a file that dies, then Supabase, then the whole app end to end. [Lecture 8 overview.](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/) Then the hackathon, where you run this trace again on a fresh problem.
