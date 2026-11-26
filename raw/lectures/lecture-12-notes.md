---
title: Lecture Notes: Building with Tool Calling and MCP
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/notes
file: c8/module-2/lecture-12-building-with-tool-calling-and-mcp/notes.html
lecture: 12
about: Lecture notes · Lecture 12 · 14 November 2026 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1283
---

# One tool call. Then an MCP server.

Two Python files, two steps.

Since Lecture 9 you have asked a model one question: which track should I choose? On its own, the model makes up the answer. On the [Tool Bench](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench) you gave it a tool by clicking. Today you write that tool in Python, in two files from [the c8-tools repo](https://github.com/Siddhant-Goswami/c8-tools):

| Step | File | What it does |
| --- | --- | --- |
| 1 | `tool_call.py` | The model asks for your function. Your code runs it. The model answers from the result. |
| 2 | `mcp_server.py` | The same function as an MCP server, so any app can use it. |

Setup: `pip install requests python-dotenv fastmcp`, then a file called `.env` with one line: `GROQ_API_KEY=your key`.

## 01 Step 1: the function

The answer lives in the [curriculum sheet](https://docs.google.com/spreadsheets/d/1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM/), one tab per track. A plain Python function reads one tab and returns each lecture with its tools:

```
# 1. A plain Python function. It reads one track's tab of the public curriculum sheet.
SHEET = "https://docs.google.com/spreadsheets/d/1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM/gviz/tq?tqx=out:csv&gid="
TABS = {"code": "368290478", "no-code": "0"}

def get_lectures(track):
    rows = csv.reader(io.StringIO(requests.get(SHEET + TABS[track]).text))
    return [row[1] + ": " + row[3] for row in rows if row[1][:1].isdigit()]
```

No model yet. Same track in, same list out, every time.

## 02 Step 1: the card

The model can't see your function. It reads a card that describes it: a name, what it does, and what to pass in. The request to Groq is the one from [Lecture 5](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/) with one new field, `tools`.

```
# 2. A card that tells the model this function exists.
card = {"type": "function", "function": {
    "name": "get_lectures",
    "description": "Lists every lecture of one 100xEngineers Cohort 8 track, with the tools it uses.",
    "parameters": {"type": "object",
                   "properties": {"track": {"type": "string", "enum": ["code", "no-code"]}},
                   "required": ["track"]},
}}

def ask_groq(messages):
    r = requests.post("https://api.groq.com/openai/v1/chat/completions",
                      headers={"Authorization": "Bearer " + os.environ["GROQ_API_KEY"]},
                      json={"model": "openai/gpt-oss-120b", "messages": messages, "tools": [card]})
    r.raise_for_status()                                          # 429 means wait a minute and run again
    return r.json()["choices"][0]["message"]
```

## 03 Step 1: the tool call

> Sketch: Six numbered arrows. 1, your code sends the question and the card to the model on the right. 2, in coral, the model sends back a tool call, get_lectures, and stops. 3, your code reads the sheet on the left. 4, the sheet returns the rows. 5, your code hands the result to the model. 6, the model sends back the answer.
>
> Caption: The same six arrows as the Tool Bench. This time your code is the server.

Send the question with the card. The model does not answer: it replies with a tool call, the name of your function and what to pass in. Your code runs the function and sends the result back. While the model keeps asking, the loop keeps running. When it stops asking, that reply is the answer.

```
# 3. Ask. The model does not answer: it asks for the function.
messages = [
    {"role": "system", "content": "For any question about the course, call get_lectures first. Answer in three sentences."},
    {"role": "user", "content": "Which track should I choose in the 100xEngineers cohort?"},
]
reply = ask_groq(messages)

# 4. While the model asks for the function, your code runs it and hands the result back.
while reply.get("tool_calls"):
    messages.append(reply)
    for call in reply["tool_calls"]:
        args = json.loads(call["function"]["arguments"])
        print("The model asked for: get_lectures", args)
        result = get_lectures(**args)
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)})
    reply = ask_groq(messages)

# 5. No more requests: this is the answer, written from the sheet.
print("\n" + reply["content"])
```

```
$ python tool_call.py
The model asked for: get_lectures {'track': 'code'}
The model asked for: get_lectures {'track': 'no-code'}

Both tracks cover the same AI fundamentals and product-building milestones, but the code track teaches
implementation with Python, FastAPI, Gradio/Streamlit, Supabase and Groq, while the no-code track uses
visual tools like Google Stitch, AI Studio, Antigravity and Vercel for the same outcomes. …
```

- **The model never touched the sheet.** It wrote a request. Your code did the work.
- **It asked twice,** once per track, on its own.
- **Every tool it names is in the sheet,** because it copied them from the result.

> That is a tool call: the model asks, your code acts.

## 04 Step 2: the MCP server

> Sketch: Before: your app holds the function and reaches the sheet. A second app has no way in. After: the function sits in an MCP server next to the sheet, at one address, and both apps connect to it.
>
> Caption: Put the function at an address once. Every app needs only the address.

Your function lives inside `tool_call.py`. Another app can't use it there. An MCP server puts it at an address any app can reach. This is the whole file:

```
import csv, io
import requests
from fastmcp import FastMCP

SHEET = "https://docs.google.com/spreadsheets/d/1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM/gviz/tq?tqx=out:csv&gid="
TABS = {"code": "368290478", "no-code": "0"}

mcp = FastMCP("100x curriculum")

# The same function as step 1. The decorator writes the card for you,
# from the name, the docstring and the type hint.
@mcp.tool
def get_lectures(track: str) -> list[str]:
    """Lists every lecture of one 100xEngineers Cohort 8 track, with the tools it uses. track is 'code' or 'no-code'."""
    rows = csv.reader(io.StringIO(requests.get(SHEET + TABS[track]).text))
    return [row[1] + ": " + row[3] for row in rows if row[1][:1].isdigit()]

# Any MCP client can now reach it at http://localhost:8000/mcp
mcp.run(transport="http", port=8000)
```

- **The function is the same** as step 1.
- **The card is gone.** `@mcp.tool` writes it for you, from the function's name, its docstring and its type hint.
- **The Groq code is gone too.** The server only runs the function. The app that connects brings the model.

Run it, leave it running, and in a second terminal ask the server what it offers, then call the tool:

```
$ python mcp_server.py                   # terminal 1

$ fastmcp list http://localhost:8000/mcp # terminal 2
Tools (1)

  get_lectures(track: str) -> dict
    Lists every lecture of one 100xEngineers Cohort 8 track, with the tools it uses. track is 'code' or 'no-code'.

$ fastmcp call http://localhost:8000/mcp get_lectures track=no-code
{
  "result": [
    "1. Orientation and State of AI 2026: None",
    "2. What is an interface; UI as the first interface: None",
    "3. PRD to UI design to frontend app: Google Stitch, Google AI Studio",
    …
  ]
}
```

| Command | Asks the server |
| --- | --- |
| `fastmcp list` | What can you do? The card comes back. |
| `fastmcp call` | Run this one, with these arguments. The result comes back. |

> MCP changes where the function lives. It does not change the function.

## 05 Your turn

In [Practice set 1, step 04](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set#s04) you tested one row and wrote what the model was missing. That missing thing is your first tool. [Practice set 3](https://100x-curriculum.vercel.app/c8/module-2/lecture-12-building-with-tool-calling-and-mcp/practice-set) walks you through both steps for your own row.

**Words from this lecture**

- **Tool**: A function your code runs when the model asks for it.
- **Card**: The description of a tool that the model reads: its name, what it does, and what to pass in.
- **Tool call**: The model's reply naming a tool and what to pass in. A request, not an action.
- **MCP server**: Tools at an address, so any app can list them and call them.
- **FastMCP**: The Python library that turns a function into an MCP server.

Keep this

Write a function. Describe it on a card. The model asks, your code runs it. To share it with any app, put it on an MCP server.

You can outsource your thinking, but you cannot outsource your understanding.
