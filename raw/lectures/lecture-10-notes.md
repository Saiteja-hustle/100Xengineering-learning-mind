---
title: Lecture Notes: Tool Calling and MCP, Part 1
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes
file: c8/module-2/lecture-10-tool-calling-and-mcp/notes.html
lecture: 10
about: Lecture notes · Lecture 10, part 1 · 31 October 2026
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2596
---

# You already derived function calling

Why models hallucinate, why more data is not enough, and how to build the bridge that supplies context automatically.

Sections 01 to 06 cover hallucination. Sections 07 to 12 build the bridge and name it. It builds on [Lecture 9](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/notes) and the API lectures ([Lecture 4](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/notes#s03), [Lecture 5](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes)). If sections 09 to 11 feel shaky, reread those first.

## 01 The test query

> Which track should I choose in 100x Engineers cohort?

> Sketch: The question goes into the bare GPT-OSS 120B model. Out comes a list of tracks that do not exist, crossed out, scored 1 out of 10. Below, the missing data: two career tracks and two execution paths.
>
> Caption: The bare model had never seen the real tracks.

- **The setup.** GPT-OSS 120B in the GroqCloud playground: a bare model, not a chat product, because that is what you build on.
- **The truth is small.** Two career tracks (Entrepreneurship, Career Accelerator) and two execution paths (Code, No Code). The site changed after the model's training cutoff.
- **Score: 1 out of 10.** A confident, well-formatted answer built on facts the model doesn't have is a **hallucination**. The diagnosis from [Lecture 9](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/notes#s04): the data was missing.

## 02 More context helps, but doesn't cure it

> Sketch: Three runs side by side. Lecture 9: the question alone, 1 out of 10. Round one: question plus tracks, 5 out of 10. Round two: question plus tracks plus curriculum.csv, 7 out of 10, still names Zapier.
>
> Caption: Same model, same question. Only the context changed, and the score stopped short of 10.

| Context given | Score | What was still wrong |
| --- | --- | --- |
| None | 1 | Tracks made up. |
| A short block on the real tracks | 5 | JavaScript and Go for Code (Python is primary, Go isn't taught). Bubble, Webflow, Zapier for No Code (none are taught). |
| The full C8 curriculum as CSV text | 7 | Still named Zapier, which appears nowhere in the CSV. |

Two side notes. The answer's framework changed shape between runs: a system that predicts doesn't retrieve. And a sheet pasted as a table reached the model as an image; it had to be plain text first.

> Supplying data to a system that predicts reduces hallucination. It doesn't remove it.

## 03 Why models hallucinate

> Sketch: A line from search engine, zero dreaming, to LLM, all dreaming. Below, a dashed box labelled LLM assistant holds client, APIs, data, tools and a small purple model box.
>
> Caption: Karpathy's framing: the model only dreams. The assistant around it is what lands in the wrong territory.

- **The room's answers:** it isn't trained to say no; output is mandatory, so it fills gaps; it is a prediction engine, not a logic engine.
- **Andrej Karpathy's framing.** Hallucination is all an LLM does; we only call it that when the dream lands somewhere factually wrong. The model has no hallucination problem; the **LLM assistant** does.
- **The assistant is the whole system:** client, APIs, data stores and a model, as in the ChatGPT we took apart ([Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes#s10)).
- **Partly an expectation problem.** If you need the correct record every time, build an orange system: client, server, database. When data is missing it returns 404 instead of guessing.

## 04 Trained never to say no

> Sketch: Hallucination equals missing context plus the trained behaviour of never saying no. Below, a bar of instruction-data records in which a sliver under 5 percent are the model declining.
>
> Caption: Fix only the context and the behavior still fills whatever gap remains. That is why the score stopped at 7.

- **The training data.** OpenOrca, an open instruction dataset: a **system prompt**, a question and an ideal response, the same shape as your practice-set sheet, repeated across about 2.9 million records.
- **The ratio.** In the roughly 30,000 records we scrolled through, fewer than 5% were the model saying it doesn't know. It is trained to predict, not to decline.
- **Familiar question, unknown entity.** It has seen thousands of "which option should I choose" questions, never 100x Engineers. So it builds a plausible framework and fills gaps with whatever was common, which is how old no-code tools got in.
- **Context** is the data that reaches the model inside its context window. The word carries through every lecture from here.

> Hallucination = missing context + a trained habit of never saying no.

## 05 Two fixes that don't work alone

- **A better prompt.** Role and goal wording raise the score, but with full context already given, it didn't remove the hallucination.
- **Temperature near zero.** **Temperature** controls randomness. At 0 with the full-context prompt, it still hallucinated: a deterministic wrong answer is still wrong. Low temperature plus a system prompt is untested; run it and report back.

> Any fix you hear is a hypothesis until your own test says otherwise. Write it as steps and run it.

## 06 Diagnose with a golden pair

> Sketch: Ideal input on top. Below, the ideal output, ticked, beside the model's output with untaught tools circled. The difference points to the reason: missing context.
>
> Caption: Input, ideal output, actual output. The difference names the cause.

1. Write the **ideal input**: the breaking query.
2. Write the **ideal output**: the 7-out-of-10 answer with the untaught tools removed. Together they are one **golden dataset** entry ([Lecture 1](https://100x-curriculum.vercel.app/c8/module-2/lecture-01-orientation/notes#s09)), the same pairs as in [Lecture 9's practice set](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set).
3. Run the input, put the actual output beside the ideal, and name what caused the difference.

Here the cause was in our own data: the curriculum says the No Code track uses UI builders but never names one. Adding the real set (Lovable, Google AI Studio, Antigravity) closes the gap. Missing context is the most common cause, which raises the next question.

## 07 Automating the paste: a data source and a bridge

> Sketch: If the reason is missing context, supply it. A data source holding the curriculum docs on the left, the LLM on the right, and a dashed line with a question mark between them: the bridge.
>
> Caption: Pasting by hand doesn't scale. Automating it needs a data source and a bridge.

You can't ask every user to paste the curriculum first. Automating it needs two things most first designs skipped:

- **A data source.** A trusted store that actually holds the context: here, the curriculum repository instructors write into. If it isn't in your data source, no model, tool, protocol or fine-tuning can supply it.
- **A bridge.** Instructors keep adding material, so the bridge must stay current with no human in the loop.

The live challenge was to connect the curriculum CSV to GPT-OSS 120B and reach the manual 7 out of 10 with no pasting. Almost nobody finished, and the blocker was the same: not being able to investigate the errors. A rented car with a driver works until it breaks; then only someone who can drive can fix it.

> You can outsource your thinking. You cannot outsource your understanding.

## 08 What the model needs to receive

> Sketch: A data source, curriculum.csv, feeds the data card. Input, instruction and data cards stack into one prompt, which goes to the LLM. Prompt equals data plus instruction plus input.
>
> Caption: The 7 out of 10 was produced by hand, so we know exactly what has to arrive.

Three parts in one prompt, the "prompt plus input equals package" from [Lecture 5](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes#s11):

1. **The input**, as typed.
2. **An instruction:** "Here is the 100x curriculum. Whenever someone asks about 100x Engineers, use it."
3. **The data:** CSV is already text, so it goes in as is.

On paper that is one chat completions call. But something has to sit between the model and the data source and fetch it. The room's instinct was an API.

## 09 Why an API alone can't be the bridge

> Sketch: A file card, curriculum.csv, that speaks no language, and a purple LLM that cannot hold a contract. Between them the word API is crossed out: nothing has been agreed.
>
> Caption: An API needs two machines that agree. Neither side here can.

An API needs two machines that agree on a language and rules ([Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes#s05)). Neither side here can:

- **The data source is a file.** It can't send a request, answer one, or return a status code.
- **The model is probabilistic.** You can't count on it to hold up its side of a contract every time.
- **No language or rules were agreed.** "Connect it with an API" was habit. Ask first what is being connected and how each side communicates.

## 10 The common language: JSON

> Sketch: Interface equals two things. One, a common language: CSV, binary and English crossed out, JSON circled. Two, a set of rules: client, server, URL, status codes, and the four methods POST, GET, PUT or PATCH, DELETE.
>
> Caption: Lecture 2's definition, applied to the model and the data source.

| Candidate | Verdict |
| --- | --- |
| CSV, plain text, Markdown | File formats, not languages. A CSV can hold English, or even JSON. |
| Binary | What machines run on, but you can't read or check it. If you can't verify, you can't build. |
| English | Works for one file, then breaks: it ties you to sources in that language and still needs translating into machine instructions. |
| JSON | Elected. |

Every orange system already speaks JSON, the web's common language, so only the model has to learn it, and GPT-OSS already reads and writes it. If the source moves to a Google Sheet, JSON still reaches it.

## 11 The server is the bridge

> Sketch: The orange deterministic zone: client crossed out, database crossed out, the server kept. The server reads curriculum.csv in JSON and talks to the purple LLM over an API in JSON. Under the server: address, action, key, package.
>
> Caption: Strip the system you have built for six weeks down to the one box that can act.

- **Reuse the rules.** Client and server, URLs, status codes, and the four methods (POST, GET, PUT or PATCH, DELETE). Every request needs an address, an action, a key and a package ([Lecture 4](https://100x-curriculum.vercel.app/c8/module-2/lecture-04-the-second-interface/post-lecture/notes#s03)).
- **Who performs them?** Not the file, and not the model. The deterministic system.
- **Only the server.** The database goes (the data already lives in the source), and so does the client (this is machine to machine). The server runs every operation, speaks JSON, reaches anything with an API, and already reaches the LLM. Nothing inside it predicts.

## 12 Function calling: the reverse call

> Sketch: Six numbered steps. 1, the person asks the server. 2, the server sends the question and the tool description to the LLM. 3, in coral, the LLM sends back a tool call asking the server to read curriculum.csv. 4, the server reads the data source. 5, the server sends the result to the LLM. 6, the LLM answers, through the server, to the person.
>
> Caption: Steps 2 and 5 run the way calls always have, server to model. Step 3 is the reversal: the model asks the server to act for it.

On 13 June 2023 OpenAI shipped this as **function calling**, now also called **tool calling**:

1. **Request.** Your app sends the input plus a description of the available functions, in JSON schema.
2. **Decision.** The model decides whether it needs a tool and, if so, emits a **tool call**: JSON naming the function and its arguments.
3. **Execution.** Your backend, the **execution environment**, runs the real query or API call and collects the result.
4. **Response.** The backend sends the result back, and the model turns it into an answer.

The only new thing is the direction. Until now your server called the model. Now the model asks the server to make a request for it, and the data lands in the context window. MCP and agent-to-agent communication build on this.

> With tool calling, probabilistic asks deterministic to act. When an agent fails, check that handoff first.

## 13 From the Q&A

> Sketch: Two ways to route. Left, purple: an English instruction lets the LLM pick among M1, M2 code, M2 no code and M3, followed most of the time. Right, orange: the LLM only extracts the keyword tool calling; the server searches keyword lists and picks the file.
>
> Caption: Move the decision you can't afford to get wrong to the deterministic side.

- **Given several tools, does every prompt call all of them?** It depends on the instruction. Routing in English ("LLMs, use M2; agents, M3") works most of the time, not every time, and routing is where you want no creativity. Better: keep a keyword list per source, ask the model only to extract the concepts, and let the server search the lists. This is **indexing**; the RAG lecture picks it up.
- **So ChatGPT goes UI to server to LLM, and back?** Yes, as the network tab showed in [Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes#s10).
- **So before 2023 no LLM could reliably tell the time or the weather?** Correct. In 2022 companies built their own servers to bridge that gap, which is what you are building now.

**Words from this lecture**

- **Hallucination**: A confident answer that lands in factually wrong territory. For the model, it is the same act as every right answer: prediction.
- **LLM assistant**: The whole system around the model: client, APIs, data, tools.
- **Context**: The data that reaches the model inside its context window.
- **System prompt**: The instruction that tells the model how to behave.
- **Golden dataset**: Ideal input and output pairs from your own experience, used to diagnose, evaluate and later fine-tune.
- **Temperature**: Controls randomness in the output. Lowering it doesn't supply missing context.
- **Data source**: The trusted store that must hold the context before any bridge can help.
- **Interface**: A common language plus a set of rules that lets two systems communicate.
- **Function calling (tool calling)**: The model asks a deterministic server to run a request for it and return the result.
- **Tool call**: The model's JSON naming the function and its arguments.
- **Execution environment**: Your backend: runs the tool call and returns the result.

## 14 Practice

Lecture 10 adds [one step to Practice set 1](https://100x-curriculum.vercel.app/c8/module-2/lecture-09-llms-from-first-principles/practice-set#s04), and opens Practice set 2. Both use the same sheet:

1. **Pick one task** you bucketed Automate or Augment, and write its golden pair before you run anything.
2. **Run it bare, then with context,** in the [GroqCloud playground](https://console.groq.com/playground). Score both out of 10 and write what was missing beside the row.
3. **[Practice set 2: write the eval](https://100x-curriculum.vercel.app/c8/module-2/practice-set-2-write-the-eval/) for that task,** on your own, about 45 minutes. Paste it into a new tab of the sheet.

Submit it with the rest of the sheet. Next week we build the reverse call live.

Keep this

A model hallucinates when missing context meets a trained habit of never saying no. A bridge to a trusted data source fixes the context half. That bridge is a deterministic server that speaks JSON and makes the request for the model: function calling.

You can outsource your thinking, but you cannot outsource your understanding.
