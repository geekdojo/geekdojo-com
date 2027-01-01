---
title: "Find a case that tells two rules apart"
description: "Design one example where sorting by delivery code and sorting by delay give different first calls."
short: "Find a missing case"
layout: lesson
weight: 3
outputs: [HTML]
takeaway: "Choose an example where two plausible rules produce different answers."
bridge: "You’ve challenged the data in the test. In a real Dispatch trial, the test itself hid a mistake."
---

Remember the assistant that picked N17 because 17 is smaller than 42? A program can make [that same lucky guess](/developing-with-ai/adoption/first-prompt/).

{{< dispatch >}}

Sorting North by code puts N17 first. Sorting by minutes late does too. Even a test for the exact North list would pass either program.

## Change the data

Suppose West depot asks to try Dispatch next. Start with just two late deliveries at West. **W03 is 5 minutes late. W09 is 20 minutes late.**

{{< choose "Which first line would expose a program sorting by code?" "W03" "Yes. W03 comes first alphabetically, but W09 has waited longer. This example separates the two rules." "W09" "W09 is the correct first call. A program sorting by code would return W03 first, giving away the mistake." >}}

What made this example useful? Explain why N17 and N42 alone could never have revealed that particular mistake.
