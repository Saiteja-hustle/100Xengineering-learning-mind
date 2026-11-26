---
title: Lecture Notes: Tool Calling and MCP, Part 2
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/notes
file: c8/module-2/lecture-11-tool-calling-and-mcp/notes.html
lecture: 11
about: Lecture notes · Lecture 11 · 13 November 2026 · Both tracks
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2770
---

# The LLM asks. The server acts. The record proves it.

One shop's Google Sheet, followed from a pasted prompt to a tool call to MCP.

[Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes) derived function calling. This lecture ran the same chain on one business, Priya's shop, and added four things: the tool schema, what to do when a tool fails, how to verify a tool call, and MCP. Tomorrow, in Lecture 12, you connect it for real.

## 01 Where tools and MCP sit

> Sketch: Four stacked layers. From the bottom: Infrastructure, Agent internet, Protocol, Tooling. Protocol and Tooling are highlighted. Tooling is what the agent can do. Protocol is how those tools are reached, such as MCP and A2A.
>
> Caption: Today is the top two layers.

An agent is a system, not an LLM with a prompt. The LLM does the reasoning; memory, tools, orchestration, feedback and security sit around it.

> Tools give an agent capabilities. A protocol defines how those capabilities are exposed.

| Protocol | Who talks to whom |
| --- | --- |
| REST | An app to a service, through fixed endpoints with fixed parameters. |
| GraphQL | An app to a service, and the app says exactly which data it wants. |
| MCP | An AI app to tools and data. |
| A2A | One agent to another agent, to hand over work. |

## 02 From Lecture 10: the LLM fills gaps

"Which execution track should I choose in 100x?" With no context the LLM scored 1 out of 10, with a short description 5, with the full curriculum 7. It still named Zapier, which is nowhere in the file. [Lecture 10 has the runs.](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s02)

- **It predicts the next token.** It does not look anything up.
- **It fills a gap with the likely answer,** and does not tell you it did.
- **Confidence is not proof.**
- **A better prompt and a lower temperature help, and neither adds a fact.** At temperature 0 you get the same wrong answer every time.

To find what went wrong, write a [golden pair](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s06): the ideal input and the ideal output, decided before you run the LLM. Then compare.

> Reducing randomness does not create missing knowledge.

## 03 Priya's shop: the paste problem

> Sketch: Priya copies the sheet at 6:40 and pastes it into the LLM. A new order arrives in the sheet at 7:10 and stays there. The LLM answers from the 6:40 copy.
>
> Caption: The sheet is right. The way it reaches the LLM is the problem.

Priya runs Northwind Goods, a home products shop. Everything is in one Google Sheet. Every morning she copies the orders into ChatGPT and asks what is pending and what to restock.

- **Repetitive.** She pastes every single time.
- **Error-prone.** She copies 40 rows. The new order is on row 41.
- **Stale.** She copied at 6:40. An order came at 7:10.
- **Doesn't scale.** Five employees need the same answers, all day.

She needs two things: a **trusted source**, which she has, and a **bridge** that fetches from it whenever a question needs it.

## 04 The sheet and its one rule

Three tabs: **Orders**, **Customers**, **Products**. Six orders: some delivered, three pending, one cancelled.

**The rule:** revenue counts every order except cancelled ones. Pending counts. Order 1046, a kettle, is cancelled, so it is left out.

| Product | Revenue |
| --- | --- |
| Kettle | 4,980 |
| Mug set | 3,960 |
| Linen | 3,870 |
| Oak board | 1,890 |

So the golden pair is ready before any model runs: "Which product generated the highest revenue?" The kettle, 4,980. You can check it in the sheet by hand.

## 05 What reaches the LLM

> Sketch: Three boxes on the left: the question, the instruction, and the data. Arrows carry all three into one box on the right, the context window, which is all the LLM can see.
>
> Caption: Three things go in. Nothing else exists for the LLM.

- **If it doesn't reach the LLM, the LLM can't use it.** An order the server never fetched does not exist.
- **Send records, not a screenshot.** Text with named fields.
- **Send only what the question needs.** A products question gets product rows, not the whole sheet. Tokens cost money.
- **Right data is not a right answer.** The LLM can still misread or miscalculate. So you verify.

## 06 The server is the bridge

> Sketch: Three boxes in a row: the Sheet that stores the data on the left, the orange Server that follows rules in the middle, and the purple LLM that predicts on the right. Arrows join Sheet to Server and Server to LLM. Below the Server, Priya, joined to the Server by an arrow.
>
> Caption: The sheet stores. The LLM predicts. Only the server can be trusted to fetch.

Google Sheets already has an API. Why not connect the LLM straight to it? The sheet only stores: it knows no questions and no business rules. The LLM only predicts: you can't trust it to run every request correctly, or hand it your keys. The [server](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s11) stands between.

> The API is the door. The server is the guard at the door.

They talk in JSON, because every field has a name and can be checked:

```
{ "sheet": "Orders", "action": "read", "range": "A1:G100" }
```

One request through the server, with no model involved:

1. **Receive** the JSON request.
2. **Validate** it. Right sheet? Allowed action? Valid range? If not, stop with an error.
3. **Select** the operation: read, add or update.
4. **Call** the Sheets API with the server's own credentials.
5. **Retrieve** the rows and give every value its field name.
6. **Return** JSON. No summary, no explanation.

| LLM | Server |
| --- | --- |
| Understands the question | Fetches the data |
| Decides what it needs | Applies the business rules |
| Writes the answer in plain English | Does the calculations, checks permissions |

- **Same request, same steps,** on Tuesday and on Wednesday. The data may change; the process does not.
- **Keys stay on the server.** Never in the browser, never given to the LLM.
- **Cancelling is an update, not a delete.** Set the status to cancelled and keep the row.

> Move whatever can't afford to be wrong to the deterministic side.

## 07 Function calling: the LLM asks

> Sketch: Six numbered arrows. 1, the server sends the question and the tool list to the LLM on the right. 2, in coral, the LLM sends back a tool call, get_orders with status pending. 3, the server reads the Orders tab of the sheet on the left. 4, the sheet returns three rows. 5, the server hands the rows to the LLM. 6, the LLM sends back the answer.
>
> Caption: Send, decide, request, execute, return, answer.

Until now the server decided what to fetch. With several tools, who picks the right one for each question? The LLM does. It reads the question and the list of tools, and instead of an answer it sends back a request:

```
{ "name": "get_orders", "arguments": { "status": "pending" } }
```

1. **Send.** The app sends the question and the list of tools.
2. **Decide.** The LLM decides whether it needs a tool.
3. **Request.** It writes the tool name and the arguments.
4. **Execute.** The server validates the request and reads the sheet.
5. **Return.** Rows, an empty list, or an error go back to the LLM.
6. **Answer.** "You have three pending orders: 1043, 1045 and 1047."

- **The request holds no orders.** It only says what the LLM wants.
- **The LLM never opens the sheet** and never sees the keys.
- **One question can take several rounds,** or several tools. With five tools the LLM calls only the ones the question needs.

This is the [reverse call](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s12) from Lecture 10: the server used to call the LLM, and now the LLM asks the server.

## 08 The tool schema

How does the LLM know a tool exists and how to ask for it? From the **tool schema**, the contract between the LLM and your server. It has five parts.

```
{
  "name": "get_orders",
  "description": "Reads orders from the Northwind Goods sheet. Can filter by status or customer.",
  "parameters": {
    "type": "object",
    "properties": {
      "status":   { "type": "string", "enum": ["pending", "delivered", "cancelled"] },
      "customer": { "type": "string" }
    },
    "required": []
  }
}
```

| Part | Says |
| --- | --- |
| Name | What to call it. Short and meaningful. |
| Description | What the tool does. The LLM picks tools by reading this. |
| Parameters | The inputs it accepts: status, customer. |
| Required | Which inputs must be given. Here none, so the LLM can ask for all orders. |
| Types | What each input is. Status is text, not a number. |

The schema is like a form: it tells the LLM what to fill in. The server still checks what was filled in before it runs anything.

> A good schema helps the LLM pick the right tool. A good server makes sure the tool is used correctly.

## 09 When the tool fails

| What happened | What the user should hear |
| --- | --- |
| **400** The LLM sent a status that doesn't exist | The request was invalid, and why. The server does not quietly fix it. |
| **401** The credentials are wrong or expired | "I couldn't sign in to the sheet." Not "there are no orders". |
| **404** The sheet was renamed or moved | "I couldn't find the sheet." |
| **500** Google Sheets is down | "I couldn't retrieve the data." |
| **Empty result** It worked, and nothing is pending | "There are no pending orders." This is an answer, not an error. |

An empty result, an error and missing data are three different things. The LLM must not smooth any of them into a made-up order.

> A real error is better than an invented answer.

## 10 Verify the record, not the sentence

> Sketch: On the left, what the LLM said: You have 4 pending orders. On the right, what the system did: tool get_orders, arguments status pending, result 3 rows, status success. They do not match.
>
> Caption: Only the record on the right can show you the sentence on the left is wrong.

A model can write a confident answer when the tool was never called, or when the call failed. So don't check the sentence. Keep an **execution record** of every tool call and check that.

```
{
  "tool": "get_orders",
  "arguments": { "status": "pending" },
  "result": ["1043", "1045", "1047"],
  "status": "success"
}
```

- **Write the expected record first:** which tool, which arguments, which result. Then run and compare.
- **When an answer is wrong, walk the chain.** Right tool? Right API call? Right rows? Right final sentence?

> Don't verify what the AI says. Verify what the system did.

## 11 MCP: one standard for every tool

> Sketch: Before: two apps each build their own connection to Sheets, Gmail and Slack, six connections in all. After: both apps speak MCP, and MCP reaches Sheets, Gmail and Slack.
>
> Caption: Before, every app builds every connection. After, every app speaks one protocol.

Priya now wants Gmail, Slack and Supabase too. Each has its own way to connect, its own formats and its own errors. A second AI app would rebuild all of them. That is the integration problem.

**MCP, the Model Context Protocol,** is one standard way for an AI app to find out what a server can do and ask for it. Like USB-C: one port, many devices.

| Term | Its job | In the building |
| --- | --- | --- |
| API | How the server reaches the sheet | The door |
| Function calling | How the LLM asks for an action | Asking for the door to be opened |
| MCP | How any AI app finds and reaches tools | The standard hallway to every door |

- **MCP does not replace APIs.** It is a layer over them. If you write your own MCP server for a database, you still define every action and every table it can touch.
- **MCP does not replace function calling.** The LLM still asks. MCP carries the request.
- **The value grows with other people's servers.** Connect to one someone already built and its tools are yours to use.
- **None of the three makes the answer correct.** You still verify.

## 12 Host, client, server

> Sketch: A chain from left to right. Priya talks to the host, the AI app, which holds the LLM and an MCP client. The client talks to the MCP server over MCP. The MCP server talks to the sheet through the Sheets API.
>
> Caption: The answer travels back along the same chain.

| Role | What it is | What it does |
| --- | --- | --- |
| Host | The AI app Priya uses: Claude Desktop, Antigravity, or one you built | Holds the LLM and runs the conversation |
| Client | A piece inside the host, one per server | Asks the server which tools it has, carries each request, brings back the result |
| Server | The program next to the data | Offers the tools, validates, calls the Sheets API, returns the rows |

"Find all pending orders", end to end:

1. Priya asks the host. She knows nothing about APIs or MCP.
2. The LLM reads the tools the host already discovered and writes `get_orders` with status pending. That is function calling.
3. The client carries the request to the Google Sheets MCP server. That is MCP.
4. The server validates it, calls the Sheets API, and reads six orders. Three are pending.
5. The three rows travel back through the client to the host.
6. The LLM writes the answer.

> The MCP server is not the spreadsheet. The MCP client is not the LLM.

## 13 Tomorrow: Lecture 12

You connect a Google Sheets MCP server in Antigravity. The order matters.

1. **Connect** the Google Sheets MCP server.
2. **Discover** the tools it offers. Look at the list; don't assume the names.
3. **Wire** one tool into a working flow.
4. **Write the verifier** before you run: expected input, expected output, expected execution record.
5. **Run,** capture the log, and compare.

Three questions to walk in with:

| Question | Answer |
| --- | --- |
| An AI has five tools. Does it call all five? | No. It picks the ones the question needs. |
| Does MCP replace APIs? | No. It standardises how an AI app reaches tools. The tools still use APIs underneath. |
| Does connecting a tool guarantee a right answer? | No. That is why you verify. |

Want to make a tool call yourself before then? The [Tool Bench](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench) takes about fifteen minutes, with [its own notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench-notes).

**Words from this lecture**

- **Source of truth**: The place the real records live. Here, Priya's Google Sheet.
- **Deterministic bridge**: The server between the LLM and the data. Same request, same steps, or an error.
- **Context window**: Everything the LLM can see while answering: the question, the instruction and the data.
- **Function calling (tool calling)**: The LLM writes a request for an action. The server runs it.
- **Tool schema**: The description of one tool: name, description, parameters, required fields, types.
- **Execution record**: The log of one tool call: the tool, the arguments, the result and whether it succeeded.
- **Verifier**: The expected record, written before the run, that the real record is compared against.
- **MCP (Model Context Protocol)**: One standard way for AI apps to find and reach tools on any server.
- **Host, client, server**: The AI app; the piece inside it that speaks MCP; the program that offers the tools.
- **A2A (agent to agent)**: A protocol for one agent handing work to another.

Keep this

The LLM asks for an action. A deterministic server executes it. The verifier proves what happened.

You can outsource your thinking, but you cannot outsource your understanding.
