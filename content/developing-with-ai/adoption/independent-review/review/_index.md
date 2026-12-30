---
title: "Ask what the reviewer missed"
description: "Look for a mistake the original test could hide."
short: "Challenge the review"
layout: lesson
weight: 4
outputs: [HTML]
takeaway: "A second reviewer can challenge how a test works, even when the result looks right."
bridge: "What would you need to see before trusting the corrected test?"
---

In a real trial of a similar Dispatch story, the plan called for two lines. A test said the command printed N17 and then N42. A second person reviewing the test asked a different question.

> Could both codes come out of the program, but Maya only see one?

## Challenge the check

Picture the cursor after typing N17. Instead of going down a line, move it back to the start of **the same line**. Type N42. What can Maya see now?

{{< reveal "Check the display" >}}
Only N42. The new code covered up the old one.

The trial’s test treated both kinds of cursor movement as a new line. It could see two codes even when Maya would see just one.
{{< /reveal >}}

The reviewer had noticed that risk and dismissed it. A separate verifier tried the faulty output. Here’s what the reviewer wrote afterward.

> I noticed that the old helper converted line endings, judged it too unlikely to matter and left it out. The verifier was right to raise it.

This was a deliberate mistake in a test copy. The original command printed the right lines.
