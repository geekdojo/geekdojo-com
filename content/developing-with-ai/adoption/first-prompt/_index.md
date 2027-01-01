---
title: "Who should Maya call first?"
description: "Write your first prompt and check the answer yourself. You can do this lesson right here or in any AI chat."
layout: lesson
unit: "Working with AI"
outcome: "Write a request you can check, even in a fresh chat."
short: "Your first prompt"
weight: 1
outputs: [HTML]
takeaway: "You gave the assistant two facts, a rule and a question. That was your first prompt."
bridge: "Maya has her first call. Now she wants the whole list in an order she can use."
---

Maya is a dispatcher. When a delivery runs late, she calls the driver. Her rule is simple. **Call the driver whose delivery is furthest behind first.**

Here are the two late deliveries on her desk this morning. Each has a short code so Maya can look up the driver. We’ll call the tool we build for Maya **Dispatch**.

{{< dispatch >}}

Before asking anyone, look at the minutes. Which delivery would you pick?

## Ask the question

A *prompt* is the message you send to an AI assistant. Here’s how I’d start.

{{< prompt >}}Maya calls the driver with the longest delay first. Delivery N42 is 12 minutes late. Delivery N17 is 35 minutes late. Which delivery should she call about first, and why?{{< /prompt >}}

Send it in a chat if you have one. Otherwise, open the sample reply below. You don’t need to install anything.

{{< reveal "Read a sample reply" >}}
“Start with N17. It’s 35 minutes late, compared with 12 minutes for N42.”

Your assistant may phrase it differently. Check the delivery code and the reason.
{{< /reveal >}}

## Try it yourself

Imagine your assistant says “Call about N17 because 17 is smaller than 42.” What would you tell it?

{{< choose "Would you accept that answer?" "Yes, it picked N17" "It got lucky. Tomorrow the smaller code could belong to the shorter delay. Ask it to compare minutes." "Ask it to compare the delays" "Exactly. The code identifies a delivery. Only the minutes tell Maya which call comes first. 35 is greater than 12." >}}

Write your own one-sentence request using the same two deliveries. If you get the right driver for the wrong reason, ask which two numbers the assistant compared.
