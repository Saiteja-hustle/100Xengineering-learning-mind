---
title: Lecture Notes: Connect Backend to the Database
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes
file: c8/module-2/lecture-07-connect-backend-to-the-database/notes.html
lecture: 7
about: Post-read notes · Lecture 7
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2616
---

# The key leaves the browser

What was said on Friday, in the order it was said. Setup, the leak, the function, the API, the first deploy. Storage is [Lecture 8](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/).

Fri 16 Oct 2026Instructor: Siddhant GoswamiCode track

## 01 The lecture in one line

- **Today:** the key left Aarav's browser. The function that calls Groq now runs on a rented machine, behind a URL anyone can call, and the key sits in an environment variable there.
- **Lecture 8, Saturday:** the same server gets memory. Things, facts and links from the Modelling Lab become a schema on Supabase, and the whole app goes live end to end.
- **Then the hackathon.** Two days, fresh problem statements, mandatory, graded on the attempt. You do what Lectures 7 and 8 did, with your own idea.
- **Done for today:** `http POST https://<your-app>.vercel.app/api/diagnose workflow="…"` returns a plan. The key is nowhere a user can see it.

The whiteboard sketches sit inside the sections they belong to. The storage half is [Lecture 8 on a whiteboard](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard).

## 02 Five things before you build

| Need | Why |
| --- | --- |
| Python, locally | Every step is a Python file you run first on your laptop. |
| An IDE | Cursor in class. VS Code, PyCharm, anything works. |
| One LLM desktop app | Free is fine. Pick one, see section 04. |
| A GitHub account | Where your code lives on the internet, and how you share it for review. |
| A Vercel account and CLI | The rented machine your API runs on. Free hobby plan. |

- **GitHub in two words.** A repository is a project. *Commit* is saving your progress, like a save file in a game. *Push* sends your saves to the repository on the internet. You can commit many times, then push once.
- **Keep the hackathon repo public.** A private repo cannot be reviewed. Code is no longer the moat. Your domain expertise is.
- **You do not have to memorise the commands.** Understand commit and push. Let your LLM desktop app run the terminal.

## 03 Rent the machine

- **Your laptop is a personal computer.** Shut it and the app is gone. Share the link, go viral, and one person's RAM and bandwidth serve ten thousand users. It will fall over.
- **Your own server is an independent house.** A rack from Amazon or a Mac mini works, and some students do it. But you own the locks, the power backup, the water tank and every attack vector on an open port. Maintenance is the real cost.
- **AWS and friends are the older rentals.** Bare machines. Still a lot of setup before you can live there.
- **Vercel is the Airbnb.** Furnished, walk in, pay for what you use. The hobby plan is free. A paid app costs about $20 a month against a machine that would cost near a lakh to buy.
- **The rule the lecture kept returning to.** Where your machine is, how you control it, what it stores, and how it serves an API. Vercel abstracts the first two. You still decide the last two.

## 04 Pick one LLM desktop app

| Tool | Ease | Speed | Note |
| --- | --- | --- | --- |
| [Codex](https://openai.com/codex/) (in the ChatGPT desktop app) | easiest | heavy on the laptop | Point it at your project folder. $20 plan, free tier exists. |
| [Claude Code](https://claude.com/product/claude-code), in the terminal | easy | fast, light | Paid. A terminal session is all it needs. |
| [Hermes agent](https://hermes-agent.nousresearch.com/) | harder to set up | fast | Runs local and open models. Most configurable. $20 for 200+ cloud models, optional. |
| [OpenCode](https://opencode.ai/) | terminal only | fastest | For people who already live in a terminal. |

- **What to use it for tonight.** Install Git and the GitHub CLI and log in with the account you created. Install the Vercel CLI and log in. Commit and push. Diagnose an error from a screenshot.
- **Paid models are not required.** Everything in this cohort runs on open or local models. Post your hardware in the chat for a local-model recommendation.

## 05 Step 01 · The leak

- **Adnan's question from Lecture 5.** If the key is in Aarav's browser, Aarav can take it, share it, and spend your credits. Right.
- **Strip Gradio to what it hides.** A text area, a button, a box for the answer, one fetch. That is `01-leak/index.html`. Gradio is a cushion over HTML, CSS and JS.
- **Click Diagnose with no key:** 401. Unauthorized. The key is missing. Paste the key into the file and it works, and now every visitor can read it: Inspect, Network, the `Authorization` header, or just the page source.
- **Never paste a key on a shared screen.** Do it on your own machine. If one leaks, revoke it.
- **Three machines, three jobs.** The client, your server, Groq's server. The whole lecture is deciding which component lives on which machine.
- **Why you cannot vibe-code this part.** An LLM will decide where things live for you, on the assumption of one hobby user. Nothing errors. Someone just quietly spends your money, or your data vanishes. There is now a marketplace of "vibe coding specialists" paid to fix exactly this. Be the specialist.

> Sketch: Aarav's browser sends a POST straight to GroqCloud with Authorization Bearer gsk and the key. Below, the Network tab shows that header in full. A stranger reads it from the tab: anyone can read it and spend your money.
>
> Caption: The leak: the browser calls Groq directly

## 06 Step 02 · Strip it to the function

- **Bare metal.** Remove every cushion and one function is left: `diagnose(workflow)` takes text in, returns a plan. Everything else was decoration.
- **This is what you deploy first.** Not the UI. The UI can call your function the way you call Groq, from anywhere, once the function has an address.
- **Set the key in the terminal.** Then run `python 02-function/diagnose.py` and type a workflow.

> Sketch: A terminal: python diagnose.py, Workflow: I edit until Sunday, and a three-line plan comes back. To the right, a single box: diagnose(workflow) returns plan. One function, no UI, no server.
>
> Caption: Strip it down to the function

Your machine

export GROQ_API_KEY=gsk_your_key_here

$env:GROQ_API_KEY="gsk_your_key_here"

- **It broke live.** The first run failed on a retired model name. Anand and Kandarp called it from the chat before the fix. Frontier models wrote this repo and still got it wrong. Diagnosing it is the skill.
- **The fix shows up as a commit.** One save, one diff, the old model name against the new. That is why the code lives on GitHub: a change log of what you got wrong and how it improved.
- **Your exercise from class.** Strip your Assignment 1 app the same way. In English first: the input, the output, the process in between. Then replace the body of this function and the API it calls. Groq today, a CRM or mail API tomorrow. The file is a template.

> If you strip out the UI, what is the one function left?

## 07 Step 03 · The function behind an API

| Dial | Your API |
| --- | --- |
| action | POST |
| address | `/api/diagnose`, under whatever URL the deploy gives you |
| package | `{"workflow": "…"}` in, `{"plan": "…"}` out |
| key | none on your API yet. The Groq key stays on your server. |

> Sketch: Your laptop posts a workflow to your server on Vercel, which holds the route POST slash api slash diagnose and the Groq key as an environment variable. The server calls GroqCloud with the key and returns the plan. Underneath, the four dials for your API: address your app on vercel.app slash api slash diagnose, action POST, key none, package workflow in and plan out.
>
> Caption: Put the function behind a route, on your server

- **FastAPI is the shortest path.** Four lines: import, `app = FastAPI()`, a decorator with the action and the address, the function under it. Read the [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) before asking an LLM to write it.
- **Why `/api/` in the address.** One folder for every endpoint, separate from static files like the page and images you add later.
- **Run it:** `uvicorn api.index:app --reload` from inside `03-fastapi`. Open `/docs`: FastAPI lists every route and its input type. Free documentation.
- **Class exercise.** Convert `diagnose.py` into this API without looking at step 03. Deepti's shipped first.

### The two lines you did not expect

```
from pydantic import BaseModel

class WorkflowIn(BaseModel):
    workflow: str

@app.post("/api/diagnose")
def diagnose_route(body: WorkflowIn):
    return {"plan": diagnose(body.workflow)}
```

- **Policy versus enforcement.** "Wear a helmet on a two-wheeler" is policy. The traffic police on the road is enforcement. Without the police, the rule is a wish.
- **Your route is a promise to the whole internet.** "Send me a workflow and I will send a plan." Someone will send an image, a video, nothing. Deterministic code has no flexibility. It throws.
- **Pydantic is the traffic police.** `WorkflowIn` says the incoming package must have a `workflow` and it must be text. Anything else is rejected with an error that names the rule broken. Two lines, a narrow job.
- **Bigger than APIs.** Lecture 1 said an interface is a common language plus rules. HTTP and JSON are the language. This is the first rule you enforce. The same layer sits between an agent and your software tomorrow, because agents are predictive and can be social-engineered. The deterministic side has to check what arrives.
- **Homework:** read about Pydantic beyond type checks.

## 08 Deploy, and read the status codes

1. **Install and log in:** `npm i -g vercel`, then `vercel login`, same account as the dashboard.
2. **Open a new terminal inside the step folder.** The live demo stalled on this: the command was run from the wrong directory.
3. **Run `vercel`.** New project, a name, accept the FastAPI it detects. Then `vercel --prod` for the production URL. `vercel dev` is only a local preview.
4. **Test from [httpie.io/app](https://httpie.io/app).** POST, your URL, body `{"workflow": "…"}`. The field name must match `WorkflowIn` exactly.
5. **Add the key on Vercel.** Project, Settings, Environment Variables. Name it exactly as the code reads it, `GROQ_API_KEY`, paste the value, save, redeploy.

| What came back | Why | Fix |
| --- | --- | --- |
| 404 | Wrong address. The deploy URL alone is not the route. | Add `/api/diagnose`. |
| 500 | Right address, the server itself failed. The key is not on that machine. | Read the Logs tab on the deployment, then add the env var. |
| 401 from Groq | Your server reached Groq without a key. | Same fix: env var, exact name. |
| 200 with a plan | Done for today. | Share the URL. |

- **You cannot type on Vercel's machine.** No terminal, so no `export`. The dashboard is the only way in. `os.environ` in your code looks there.
- **Never hardcode the key to make the 500 go away.** That undoes the whole lecture.
- **What the room watched happen.** An idea, a design of which component lives where, one function, an API around it with validation, a deploy, env vars, a live URL on a rented machine. Five years ago that was five people: UI, backend, API, deployment, ops.

## 09 Step 04 · Gradio becomes a client (tonight)

- **One line changes.** Gradio posts `{"workflow": …}` to your URL and shows `plan`. No key in the file. The key lives on the machine that spends the money.
- **Run it against the live server:**

API_URL=https://<your-app>.vercel.app/api/diagnose python 04-gradio-client/app.py

> Sketch: A laptop runs Gradio: a text box and a Diagnose button. It posts to your server's URL and holds no key. Your server holds the key and calls GroqCloud. The key lives on the machine that spends the money. A note: Gradio runs on your laptop only, fixed in Lecture 8.
>
> Caption: Gradio becomes a client, with no key

- **Write down every error you hit.** Status code, message, what fixed it. Post them tonight. Lecture 8 opens with the common ones.
- **The debt left.** Gradio runs on your laptop only, and the server forgets every plan the moment it answers. Both are Lecture 8.

## 10 From the chat

- **"My output is a Google Sheet."** The format is not the content. Send JSON from the API and convert to CSV or XLSX on the user's device. Keep the API layer thin. A phone without a spreadsheet app still gets the data.
- **"Can I mock the LLM and build only the deterministic part?"** Yes. Start from your golden input and output pair, build the deterministic path, then add the LLM as one more API call.
- **"Localhost URL in the chat."** Nobody outside your machine can open it. Send a screenshot.
- **"Can we have a gap before the hackathon?"** No. The gap is never enough. The hackathon is about the attempt, and it shows you the gaps faster than another week of reading.
- **"Codex slows my laptop."** Use Claude Code or Hermes in the terminal instead.
- **"Where does the project live, laptop, GitHub or Vercel?"** All three. Build on the laptop, push to GitHub, GitHub connects to Vercel.

## 11 Next: Lecture 8, Saturday 6 pm

- **Storage as a component.** A decision framework: inside the server or outside, and when.
- **The file dies.** Plans saved to `memory.txt` work locally and fail on Vercel. See [scenes 6 to 8](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard#s06).
- **Things, facts and links become a schema** on Supabase, and the server remembers. [Scenes 9 to 14](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard#s09).
- **End to end,** then a recap of the full trace to follow in the hackathon. [Scenes 15 to 20](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/whiteboard#s15).
- **Bring:** your live URL from step 03 and your Modelling Lab tables.

**Words from this lecture**

- **repository**: A project on GitHub. All its files, and every save you made.
- **commit**: A save of your progress with a one-line reason. Local until you push.
- **push**: Send your commits from the laptop to the repository on the internet.
- **deploy**: Put your code on a rented machine with a URL. `vercel --prod` is the production one.
- **environment variable**: A named value the machine holds outside the code. Where keys live. Set with `export` on your laptop and in the dashboard on Vercel.
- **endpoint**: One address on your API, such as `/api/diagnose`, with one action.
- **FastAPI**: The Python framework that turns a function into an endpoint in four lines, and documents it at `/docs`.
- **Pydantic**: The data validation library FastAPI uses. The traffic police for everything that arrives.
- **business logic**: The one function that takes the input and makes the output. Everything else is around it.
- **CLI**: Command line interface. The Vercel CLI and the GitHub CLI let your terminal, or your LLM desktop app, talk to those machines.

Keep this

Three machines: the user's, yours, and the one you pay for. The hardest bugs are not missing semicolons. They are components living on the wrong machine, and nothing errors when that happens. Strip the app to one function, put it behind an address with a traffic police at the door, and keep the key on the only machine you control. In Lecture 8, that machine learns to remember.
