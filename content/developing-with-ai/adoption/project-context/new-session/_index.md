---
title: "Ask a fresh session to explain the rule"
description: "Check whether a new assistant can find the reason behind Maya’s list without seeing your previous conversation."
short: "Test the brain"
layout: lesson
weight: 6
outputs: [HTML]
takeaway: "You can hand off the product brief, the owner’s decision and the testing principle. A new session can explain the work and point to the sources."
bridge: "Maya still has to ask a chat for her list every morning. In Unit 3 you’ll turn her request into a change an agent can build."
---

Set aside the earlier conversation about Dispatch. Give the next assistant the morning’s deliveries and a question. Leave the rule out this time.

**On paper**, play the part of the new assistant. Use only your Dispatch notes. If you missed a lesson, borrow the notes below.

{{< reveal "Borrow the practice notes" >}}
- **Product brief.** Maya dispatches drivers at North. At the start of each shift she needs to know whom to call first.
- **Owner’s decision for Dispatch.** List only late deliveries for the selected depot, longest delay first, one code per line. Each depot makes its own calls. Mixing the lists could send a dispatcher to the wrong driver.
- **Engineering principle.** If order affects a person’s next action, test the exact items in the order they receive them.
{{< /reveal >}}

## Try the handoff

> N42 at North is 12 minutes late, N17 at North is 35 minutes late and S03 at South is 60 minutes late. What list does Maya need? Why? How would you test it?

Underline the part of each note that supports the answer. Could you get the whole answer from the brief alone?

{{< reveal "Check the handoff" >}}
```text
N17
N42
```

The **brief** puts Maya at North. The **decision** excludes S03 because South handles its own calls. At North, 35 minutes puts N17 ahead of N42 at 12 minutes. The **principle** calls for checking both lines in order.

{{< /reveal >}}

If an answer is missing, improve the note and try again. Resist the urge to give away the answer in the question.
