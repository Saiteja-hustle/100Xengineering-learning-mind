---
title: Tool Bench Notes: Tool Calling and MCP, Part 2
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench-notes
file: c8/module-2/lecture-11-tool-calling-and-mcp/bench-notes.html
lecture: 11
about: Tool Bench notes · Lecture 11 · Both tracks
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1915
---

# Make the reverse call yourself

One tool call by hand, a tool card that passes its tests, a server that runs the loop, and the card moved next to the data: MCP.

In [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s12) you derived function calling on paper, and the [Lecture 11 notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/notes) follow it through one shop's sheet: the LLM asks, the server acts. Here you run it yourself on the [Tool Bench](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench), one section per step. Both tracks do the same steps; the code track also gets the Python under steps 4 and 5.

## 01 The bench

> Sketch: Three boxes in a row: the Sheet that holds the data on the left, the orange Server that follows rules in the middle, and the purple LLM that predicts on the right. Arrows join Sheet to Server and Server to LLM. Below the Server, You, joined to the Server by an arrow.
>
> Caption: You only talk to the server. The server talks to the sheet on its left and the LLM on its right.

- **Nothing on the bench is simulated.** The LLM is GPT-OSS 120B on Groq, the sheet is the real curriculum sheet, and the server is a real route.
- **The wire** lists every message that crossed, with the exact JSON. Things that are not messages, like the server picking a row, show as dashed notes.
- **Nothing hidden.** No system prompt, no changed settings: each request is exactly what the wire shows, so you can repeat any run in the [GroqCloud playground](https://console.groq.com/playground).
- **Your key.** Every model call runs on your own Groq key from [Lecture 4](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/playgrounds/request-builder). It stays in your tab and is not stored. The whole bench costs about 35 calls, well inside the free tier.

## 02 Ask: nothing reaches the sheet

> When is Lecture 12 of 100xEngineers Cohort 8, and what is it about?

- **The LLM was trained before this course existed.** It either says it doesn't have the schedule or makes something up.
- **Check it yourself.** Open the curriculum sheet and find the row that starts **12.**
- **Count the wire.** Four messages: you to the server, the server to the LLM, and back. None went to the sheet.

> The data sits one box away, and nothing connects the LLM to it.

## 03 Carry one tool call by hand

> Sketch: Six numbered arrows. 1, the server sends the question and the card to the LLM on the right. 2, in coral, the LLM sends back a tool call, get_lecture 12, and stops. 3, you press run and the server fetches from the sheet on the left. 4, the sheet returns row 12. 5, the server hands the row to the LLM. 6, the LLM sends back the sentence.
>
> Caption: Step 2 is the only thing the LLM does that is new: it writes a request instead of an answer, and stops.

The same question, plus a ready-made **tool card**: a description of one tool the server can run. The LLM reads the card and, instead of answering, sends back a request:

```
"tool_calls": [{
  "id": "call_…",
  "type": "function",
  "function": { "name": "get_lecture", "arguments": "{\"number\": 12}" }
}]
```

- **It waits at the server.** Nothing happens until someone runs it. Today that someone is you: press Run, and the server fetches row 12.
- **Hand the row back.** The server sends the LLM the whole conversation again, plus the row in a message with `"role": "tool"`. Now the LLM has the data, and it writes the sentence.
- **It predicts, so it can wobble.** Sometimes it answers without asking, or writes a call Groq can't read. Ask again.

> The LLM touched the sheet zero times. It wrote a request and a sentence. The server did everything in between.

## 04 Write the tool card against tests

> Sketch: The tool card on the left with three fields: Name, get_lecture. Use it when, returns one lecture, by number. It needs, the lecture number. Arrows map each field to the JSON the server sends: name, description, parameters.
>
> Caption: Three plain fields on the bench. The server sends them to the LLM as this JSON. The LLM reads nothing else about the tool.

Step 3 hands you an empty card named `tool_1`. Before writing a word, mark what each question should do. That is the golden pair from [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s06), and the check you write before the run, as in [Practice set 2](https://100x-curriculum.vercel.app/c8/module-2/practice-set-2-write-the-eval/).

| Question | Should |
| --- | --- |
| When is Lecture 12 of 100xEngineers Cohort 8, and what is it about? | Call the tool, with 12 |
| Which tools do we use in the seventh class? | Call the tool, with 7 |
| What is an API? | Answer itself |
| Is session ten a combined one or separate? | Call the tool, with 10 |
| In lecture 3 of Harvard CS50, which language is taught? | Answer itself |

Then edit the card and run until all five pass. Same LLM, same questions; only the card changes. In our runs:

| Card | Passed, out of 5 |
| --- | --- |
| Empty | 3 |
| "Gets a lecture by number" | 4 or 5. It calls the tool for the CS50 question too. |
| Says what it returns, when to use it, when not to, and what the number is | 5, every run |

- **When stuck:** say what the tool returns, when to use it, and when not to (any course, or only ours?). Then say exactly what the input is. Change one thing and run again.
- **A tool card is an interface written in English:** a common language plus rules, as in [Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes#s05). The tests are how you know it holds.
- **Words have a limit.** Some routing no wording fixes reliably. Then the server has to check, as in [Lecture 10's routing by search](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s13).

## 05 Switch the server on

> Sketch: You send one question to the server and get one answer back. Between, the server runs the loop on its own: question and card to the LLM, a tool call back, a fetch from the sheet, the row back, up to three rounds.
>
> Caption: Every button you pressed in step 2 is now a rule in the server.

- **Flip By hand to On** and ask anything about a lecture. The server sends the card, runs whatever the LLM asks for, hands back the result, and repeats until the LLM answers, up to three rounds. The server decides when the loop stops.
- **Try Lecture 40.** The server returns an error, there is no lecture 40, and the LLM passes that on instead of inventing one.
- **Download the log.** The call, the arguments, the result and the answer. That log is the proof the tool was called with the right input.

For the code track, the bench prints this loop in Python with your own card in it. The core:

```
for _ in range(3):                      # the server decides when the loop stops
    msg = ask_groq(messages, [CARD])    # one chat completions call
    if not msg.get("tool_calls"):       # no request: this is the answer
        print(msg["content"]); break
    call = msg["tool_calls"][0]         # the LLM asked; the server acts
    result = get_lecture(**json.loads(call["function"]["arguments"]))
    messages.append(msg)
    messages.append({"role": "tool", "tool_call_id": call["id"],
                     "content": json.dumps(result)})
```

> Purple wrote the request and the sentence. Orange did everything in between, the same way every time.

## 06 Move the card: MCP

> Sketch: Before: App 1 and App 2 each keep their own copy of the card and the fetch code, and each reaches the sheet. After: the card sits with the sheet's server, and App 1 and App 2 both connect to that one address.
>
> Caption: Put the card and the fetch code where the data is, once. Every app needs only the address.

A second app wants your tool. Today the card and the fetch code live inside your server, so the second app would need a copy of both, and so would a third. Step 5 moves the card to the sheet's side. Your server no longer knows the tool; it has to ask.

| Message | Means |
| --- | --- |
| `initialize` | Hello. Here is who I am. |
| `notifications/initialized` | I'm ready. |
| `tools/list` | What can you do? Your card comes back. |
| `tools/call` | Run this, whenever the LLM asks. |

Ask the same question again: the loop is the same, but the fetch now goes to the sheet's server. Those four messages are the **Model Context Protocol**, **MCP**. Any app that speaks them can use any MCP server, whatever the tool.

- **Try the address in a second app.** Copy it and open [the second app](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/second-app). It has never seen your card or your sheet. Paste the address and ask.
- **Code track:** under step 5 the bench prints the same server in Python (FastMCP) and a second app in Python (a FastMCP client), built from your card.

> Tool calling is the LLM asking. MCP is where the tool lives, so that any app can ask.

## 07 Do it with your own sheet

The same steps, on your [Practice set 1](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set) sheet:

1. **Share it as a viewer.** In the sheet: Share, General access, "Anyone with the link", Viewer.
2. **Copy your own tab's link,** not Aarav's example tab. It ends in `#gid=` and a number. Paste it on the bench after step 5 and check the tab and first row it shows.
3. **Write five questions:** three your sheet can answer and two the tool should not be used for. Mark them before you run anything.
4. **Write the card** until all pass. On your sheet the tool searches your rows for the words the LLM sends, so "It needs" says what those words should be.
5. **Switch the server on, move the card,** and copy your own MCP address into the second app.

Anyone with your address can read what the tool returns, the same as anyone with your sheet link. Share it only where you would share the sheet.

**Words from this lecture**

- **Tool card**: The description of one tool: its name, when to use it, and what it needs. The LLM reads only this.
- **Tool call**: The LLM's JSON naming the tool and its arguments. A request, not an action.
- **Tool result**: What the server got back from running the call, handed to the LLM with `"role": "tool"`.
- **The loop**: The server repeating model call, tool run, hand back, until the LLM answers or the server stops it.
- **The wire**: On the bench: every message that crossed, with its exact JSON.
- **MCP server**: A server that keeps tools next to the data and answers `tools/list` and `tools/call` for any app.
- **MCP (Model Context Protocol)**: The shared messages any app uses to find and call tools on any MCP server.

Keep this

The LLM writes a request and stops; the server runs it. The tool card is the only thing the LLM knows about the tool, so write it against tests marked before the run. Move the card next to the data and any app can use it with one address: that is MCP.

You can outsource your thinking, but you cannot outsource your understanding.
