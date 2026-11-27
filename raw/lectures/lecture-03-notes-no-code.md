---
title: Lecture Notes: PRD to UI design to frontend app
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-03-building-ui/notes-no-code
file: c8/module-2/lecture-03-building-ui/notes-no-code.html
lecture: 3
about: Lecture notes · Lecture 3 · 26 September 2026 · No-code track
taken: 2026-11-27
site_commit: 51f573a
words: 2649
---

# Decide what it does, then draw it.

We took one salon's problem from four questions to a flow, two files, screens in Stitch and an Android app on a phone.

In [Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes) the screen was the first interface: where a person meets your product. In [First Proof](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/assignment-1) you tested whether your idea is worth building. Today we took one idea all the way to a screen you can tap, and wrote no code.

## 01 A haircut nobody sees before the cut

We kept one example all session, a real project: a boutique salon with several branches and no software at all.

Every client walks in with a reference: a film star, a photo from Pinterest, a saved reel. You say one thing, the barber understands another, and you find out when the haircut is finished. Hair does not grow back overnight, so there is no trial and error.

So the gap is one sentence: nobody sees the result before the cut. The proposed product closes it.

> Sketch: Six steps in a row. The client brings a reference photo, takes a selfie, and the app makes a preview of the style on the client's own face. The barber and the client look at the preview together, then the haircut happens, then the result is compared with the preview.
>
> Caption: The preview and the talk with the barber sit before the haircut. That is the whole product.

The instructor had already put the idea through the First Proof skill, over two hours of talking with Claude. It left two files and some open risks. Will the barber use it? Will the preview look real enough to trust?

What should you settle before you open a design tool?

## 02 Four questions before any screen

The room answered four questions in the chat, about this salon.

| The question | What the room said |
| --- | --- |
| Who is the user? | People who need a haircut. Sharper: anxious people. |
| What problem are we solving? | What you expect against what you get. Not appointments. |
| What is the most important moment? | The moment the barber makes the first cut. |
| What would make it a success? | An accurate preview and a satisfied client. |

The slide then sorted the work into four boxes.

> Sketch: Four boxes in a row joined by arrows. Problem space: the gap, the user, the guess, the open risks. Product decisions: the moment, the barber's role, what we will not build. Solution space: the experience. Screens come last.
>
> Caption: Screens are the last box. Three boxes of thinking come first.

Working through the first three boxes before the fourth has a name: **product thinking**.

> Decide what deserves to exist before you decide what it looks like.

The product is used by people. Which people?

## 03 Who touches it, and where

We listed everyone who touches the product: the client, the barber, the receptionist, the salon manager, the owner, marketing.

> "If the salon launches this tomorrow, whose behaviour changes the most?"

The barber's and the client's. And if the barber ignores the preview, nothing else matters. So the barber has to be inside the flow, not after it.

For each person we wrote three things: what they need, what they do, and where they meet the product. That place is a **touchpoint**. For the barber: needs the reference photo, cuts to match it, meets the product at the chair.

Where should it live: a website, a phone app, WhatsApp, a screen in the salon? The instructor chose a website that also works like an app on a phone. People find a style at home and bring it to the salon, so it must work in both places. WhatsApp came second: a long chat buries the details the barber needs.

We know who and where. What happens, step by step?

## 04 The flow first, then the screens

The instructor showed a first rough screen for the salon and asked what was wrong with it. The chat: no images, too much text, too many buttons, no idea which one to press.

The button that tells you the one thing to do next is the call to action, or **CTA**. That screen had many buttons and no CTA. Nothing looked more important than anything else: it had no hierarchy.

Better colours would not save it, because the trouble is in what happens. What happens to the user, step by step, is the **UX** (user experience). What it looks like is the UI.

> A good UI cannot rescue a broken experience.

So we wrote the flow first. You discover a style, select it, take a selfie and generate the preview. Then you review it with the barber, who knows your hair type. Then the flow became screens.

> Sketch: Six screens in order: Home, Style, Camera, Preview, Booking, Profile. Below them, four states every screen can be in: loading, empty, error and success.
>
> Caption: The screens fall out of the flow. The four states underneath are the part people forget.

A screen is not one picture. It looks different while the AI is working, when there is nothing to show, when something fails, and when it works. Each is a **state**. What does the client see if the image never comes back?

> A confident wrong preview is worse than showing nothing.

You now know what each screen must do. How do you tell an AI tool what it should look like?

## 05 Learn the names of what you see

In words, so you need the words. We went through a design handbook in two passes.

First, looks. The slide had 13 popular styles, each with a name, and the room matched them to apps. The one called material is Google's. Glass is Apple today. Neo-brutalist is Gumroad. Which is right depends on your users and the apps they open every day. For this salon the room settled on premium and minimal.

Second, parts. Every screen is built from named parts: a search bar, a primary button, a card, a toggle, a bottom navigation bar. Each one is a **component**. The handbook lists about 40 to 45 common ones.

Why learn the names? Because "swap the radio buttons for a toggle" gets you exactly that, and "make it nicer" gets you anything.

> The more exact your words, the more the result is yours.

To practise, name the components in WhatsApp next time you open it. On a website, the Inspect tool from [Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes#s10) shows what the developers called each part.

Also choose phone or laptop. A phone is touched and held upright; a laptop is wide and driven by keyboard and pointer. One interface made for both usually fits neither.

That is a lot to remember each time you prompt. Where do you keep it?

## 06 Write it into two files

You keep it in files a tool can read. First the room answered five questions for the salon. Who are the users? What are they trying to do? What should happen? What are the constraints? What should it feel like?

The first file holds what the product must do. It is the product requirements document, or **PRD**. You do not write it by hand. A second Claude skill, Discovery to PRD, does it with you:

1. You give it your two First Proof files.
2. It fills the 14 sections of a PRD from them.
3. It asks you only about the real gaps: what is missing or half covered.
4. It asks for the look: the logo, the colour palette and reference pictures.
5. It hands back two files: the PRD and a second file named **design.md**.

design.md holds the users, the flows, the screens, the components, the states and the look. It is sections 01 to 05, written down once.

> Sketch: Your two First Proof files go into a Claude skill, which asks about the gaps and returns two files, the PRD and design.md. Both go into Stitch, which draws the screens. The screens go to AI Studio, which makes a working app.
>
> Caption: Everything left of the two files is thinking. Everything right of them is a tool reading that thinking.

## 07 Stitch draws the screens

[Stitch](https://stitch.withgoogle.com) is Google's tool that draws app screens from a description. It is a test version, so expect rough edges. The room followed along with the instructor's two salon files.

1. Open Stitch and choose App, not Website.
2. Click the paint palette button, choose "Start with your design", and upload design.md.
3. Upload the logo, and paste the address of the brand's website so Stitch can pick up its look.
4. Click Continue. Back on the main screen, paste the whole PRD into the box and click Generate.
5. Copy section 14 of the PRD (the screens, with the user flow), paste it into the chat box at the bottom, and generate again.

**The trouble the room hit.** Someone got only three screens. That is normal after step 4. Section 14 of the salon's PRD lists seven, and step 5 brings the rest. If it still stops at three, ask it to redo the step.

Then we tried the shortcut. No files: one spoken paragraph, straight into Stitch.

> "I'm building an app for a salon that helps me generate hairstyles even before the barber does the haircut. I give a reference style that I like, and also my selfie..."

It drew screens, but they did not look like the salon. With no design.md, Stitch never picked up the brand. Same tool, same idea: the files were the difference.

## 08 The first output is never the design

The instructor put up Stitch's first screens and asked again: what is wrong? The chat answered in the new words. A lot of text. Too many CTAs. No visual hierarchy.

Then he fed those words back to Stitch, in three ways.

- **By voice.** Stitch has a mode you can talk to. He said: "Reduce the amount of text. Make it minimal. Focus on visual hierarchy, focus on CTA. Follow the brand guidelines." It changed only a couple of screens, so he went back to typing.
- **By text, on many screens.** Select every screen that has the problem and type once: "Reduce the amount of text, have a clear CTA."
- **By pointing.** Select one area of one screen, choose edit with AI, and say what you want: "it needs to be center aligned".

His prepared version of the salon app took about five rounds like this. One click also makes a web version of a screen, or its empty state. That is what a screen shows with nothing in it yet, like WhatsApp with no chats.

To review your own screens, ask four things. Is the hierarchy right? Is the CTA clear? Does each screen lead to the next? Does it look like the brand? Then name three things to keep, three to change and one to remove, and type them in.

## 09 AI Studio makes the screens work

Stitch gives you pictures of screens. [Google AI Studio](https://aistudio.google.com) turns them into screens you can tap through: the **front end** of the app.

1. In Stitch, select all your screens and export them as a zip file. Inside is design.md, and for every screen a picture and its code.
2. In AI Studio, choose the "Build an Android app" option before you type anything. Skip it and you get a web app.
3. Paste section 14 of the PRD again, with one line above it: "Create an Android mobile app to do this."
4. Attach the picture of each screen from the zip, and design.md.
5. Click Build and wait. Ours took 5 to 10 minutes; one learner's took 15.

**Why the zip?** Stitch has a button that sends screens straight to AI Studio. For most of the room it carried only one screen. If that happens, use the zip.

**No Install button?** Then you built a web app. Typing "Android app" in the prompt is not enough. Start again with the option picked, because the two kinds of app are written in different code.

To put the app on an Android phone, turn on developer mode. On the instructor's Samsung: Settings, About phone, Software information, then tap "Build number" 10 to 15 times. Open Developer options, switch on USB debugging, and connect the phone to your laptop by cable. In AI Studio click "Install on your device" and allow it on the phone.

It ran. He took a selfie, got three looks, picked one and reached "Ready to cut". That is the flow from section 04, on a phone.

A change is one more prompt. He took a screenshot of the last screen inside AI Studio and typed one line. "I want confetti when he clicks on the button start next chair session." He installed again, and there was confetti.

Even a change that small takes minutes in an Android app, and spends your free credits.

> Change the design in Stitch. Come to AI Studio when you are happy with it.

**Check yourself.** Answer each one aloud before you open it.

**You give Stitch one spoken paragraph about the salon and no files. What will be missing from the screens?**

The brand. Without design.md, Stitch never picked up the salon's look. The files are how your decisions reach the tool.

**A friend wants to polish the colours in AI Studio, "because that is the real app". What is wrong with that?**

Every change to the Android app takes minutes and spends credits. Settle the design in Stitch first.

**The client takes a selfie and the preview never comes back. Which part of the plan covers that?**

The states. Decide the loading and error states in advance. Showing nothing beats a confident wrong preview.

**Words from this lecture**

- **Product thinking**: Deciding what deserves to exist before deciding what it looks like.
- **Touchpoint**: The place where a person meets your product: a phone, a chat, a screen in the shop.
- **UX**: User experience. What happens to the user, step by step.
- **CTA**: Call to action. The one button that tells the user what to do next.
- **State**: One of the ways a screen can look: loading, empty, error or success.
- **Component**: A named part of a screen, such as a search bar, a card or a toggle.
- **PRD**: Product requirements document. One file that says what the product must do. Ours has 14 sections.
- **design.md**: One file that says how the product should look and behave, written so a design tool can read it.
- **Front end**: The part of an app the user sees and taps.

Keep this

Decide what happens before what it looks like: the user, the moment that matters, the flow, the screens and their states. Write those decisions into two files, a PRD and design.md, and Stitch draws screens that are yours. Fix the design in Stitch, then let AI Studio make it work.

## 10 Your turn: your idea, as far as AI Studio

Do tonight what the room did, with your own idea from First Proof.

1. Run the Discovery to PRD skill in Claude with your two First Proof files.
2. Generate your screens in Stitch, then keep three things, change three and remove one.
3. Build it in AI Studio and take a screenshot of it running.

The instructor's salon files (the PRD, design.md and the Discovery to PRD skill) are on the LMS, under Week 1, PRD TO PRODUCT.

You can outsource your thinking, but you cannot outsource your understanding.Next: the app leaves AI Studio and goes into Antigravity.
