---
title: "What should the next chat remember?"
description: "Separate the part of Maya’s request you can reuse tomorrow from the facts you’ll need to replace."
layout: lesson
unit: "Giving AI a memory"
outcome: "Give a fresh session enough context to explain a product decision and how to check it."
short: "Meet the brain"
weight: 2
outputs: [HTML]
takeaway: "Keep the rule and the reason where the next session can find them. Supply fresh delivery data each morning."
bridge: "Where could you put those notes so a new assistant knows which ones to read?"
---

Maya dispatches drivers at North. South has its own dispatcher. She needs the late deliveries for her depot, longest delay first, one code per line. Here’s the morning list from [the end of Unit 1](/developing-with-ai/adoption/first-prompt/fresh-chat/).

{{< dispatch "south" >}}

Today, N17 comes first. If you give tomorrow’s assistant this whole conversation, it could still tell Maya to call about N17 long after that driver has arrived.

## What would you keep?

Imagine you have a blank sheet titled **Dispatch**. You’ll hand it to whoever helps Maya tomorrow. Write down one instruction they can use before the new list arrives.

{{< choose "Which sentence belongs on that sheet?" "Maya should call about N17 first." "That worked this morning. Tomorrow another driver could be further behind, or N17 could be on time." "Start with the longest delay at Maya’s depot." "Yes. The rule survives a change of drivers, codes or delays. You can work out the first call once you have tomorrow’s numbers." >}}

## Give the rule a home

The **brain** in Geekdojo AI OS is a set of linked notes that you and your coding assistants can read together. A new session can look up who uses Dispatch, which choices you made and how to check the work. You can open those same notes and correct them.

Write a second sentence explaining why Maya skips South. Keep both sentences for your practice brain. A piece of paper is enough for this whole unit.

{{< reveal "Compare your notes" >}}
“Maya needs the longest delay at North first. South has its own dispatcher, so a South delivery could send Maya to the wrong driver.”

Keep this morning’s numbers separately. They’ll make a useful example for testing the rule.
{{< /reveal >}}

<p class="moved-lesson" id="record-the-answer-once"><a href="/developing-with-ai/adoption/project-context/decision/#record-the-answer-once">Record the decision in Lesson 2.4</a>.</p>
