---
title: Troubleshooting: Lecture 6
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/troubleshooting
file: c8/module-2/lecture-06-databases-and-domain-modelling/troubleshooting.html
lecture: 6
about: Troubleshooting · Lecture 6
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1050
---

# When a check is a cross

The first check on a brief says what is wrong. From the second check on, every cross also says where. Fix one thing, check again.

## 01 The Crosses You Should Expect

**No table for …**

Cause

The brief names a thing you have not given a table, or your table's name is too far from it (the checker accepts singular, plural and common synonyms).

Fix

Add the table, or rename yours to the noun the brief uses.

**… has no key**

Cause

No column is marked **key**. Every row needs an address so other rows can point at it.

Fix

Add an `id` column and tick key. The builder does this for every new table; you removed it.

**… has no pointer to … / Nothing links … and … yet**

Cause

The link exists in the brief but not in your tables. The many side needs a column holding the other table's key.

Fix

On the many side, add a column named the other table singular plus `_id`, tick **points to**, and pick the table.

**… is a pointer but does not point to …**

Cause

You ticked **points to** but left the dropdown on "which table?", or picked the wrong one.

Fix

Open the dropdown under the column and pick the table the brief names. If it is not in the list, that table has no name yet.

**… should be a pointer to …**

Cause

The column is there, with the right name, but it is a plain column. A name alone does not make a link.

Fix

Tick **points to** on it and pick the table.

**… points the wrong way**

Cause

The one side carries a pointer to its many side: a `pet_id` on owners. One cell cannot hold many pets.

Fix

Remove that column. The many side already carries the link.

**Link missing: …**

Cause

The table is there but has no pointer to the other side. On a first check it asks "which side has only one to point at?" instead of naming it: ask the two questions both ways, as in Level 3.

Fix

Same as "has no pointer to": add the column on the many side, tick points to, pick the table.

**… must be marked unique**

Cause

The brief says exactly one row per parent (one summary per post). A plain pointer allows many.

Fix

Tick **unique** on the pointer column. A second row for the same parent is then refused.

**… is missing …, and that is the point of this brief / A fact this brief is about is missing**

Cause

The one column the brief is about (quantity, grade, start date, status) is not on the table where it belongs.

Fix

Re-read the brief's last line. The column describes exactly that row, usually the pairing row.

**Two tables share the name … / … has two columns called …**

Fix

Rename or remove the duplicate. Pointers cannot tell twins apart.

**… is a pointer with no table to point at**

Cause

The dropdown is still on "which table?", or the table it pointed at was deleted or renamed.

Fix

Pick the table again.

**… could use a … column**

Cause

A suggestion, shown with a dot. It never blocks done.

Fix

Add it if the brief's product would need it. Otherwise ignore.

## 02 The Lab Itself

**My progress disappeared**

Cause

The lab saves in this browser on this device. A private window, another browser, cleared site data or another device starts empty.

Fix

Use the same browser. Take your screenshots as you go.

**"Lock it in" stays grey**

Fix

Write a few words in the line above it. The reveal comes after you lock your line in, and the line is worth +15. Skip moves on without it.

**A level says it builds on Level 1**

Cause

Levels 2 and 3 work on the six blocks you uncover in Level 1. Until they are found, the board shows "?" blocks.

Fix

Press "Play Level 1" and find the six blocks. You do not need every word, only the blocks.

**How are stars counted?**

By misses in that level: none or one is three stars, up to four is two, more is one. A right call is +10, +5 on a retry, and +5 more on a streak of three. In the Arena a failed check or an opened hint counts as a miss, and "Load my board" on brief 1 caps it at two stars.

**Can I replay a level for more stars?**

Yes. "Play again" on the win card, or "Restart" in the top bar, wipes that level only and keeps your best score. Levels that build on it keep working once you finish it again.

**Practice set deliverables 2 to 4 will not tick**

Cause

They tick themselves from the lab: 2 when you beat Level 5, 3 at six Arena briefs, 4 when Level 7 is finished. They read the lab's save in this browser.

Fix

Finish the level in the same browser, then reload the practice set.

**Level 5 shows dashed boxes**

Cause

Level 5 only draws what you placed. A dashed block or column is one you have not found, placed or linked yet.

Fix

Click "place it" on the dashed piece; it takes you to the level that places it.

**What do I do with the downloaded sheets?**

One CSV per table, with two sample rows. Open them in Google Sheets or Excel to see your model as sheets. Next week they are a starting point for the storage box.

**What goes in my HLD's storage file?**

The tables from Level 7, by name. If your app only ever needs who said what and when, one file is a fine answer. Say so, and say where it lives.

**I want to start over**

"Start again" on a builder resets only that brief. "Restart" in a level's top bar wipes only that level. "Reset the whole lab" at the bottom of Level 7 wipes everything on this device, including your stars and points.

## 03 Still Stuck

Post a screenshot of the cross and your tables in the Discord channel. Office hour Thu 15 Oct, 8:30 pm IST. More: [notes](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes) · [practice set](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/practice-set).
