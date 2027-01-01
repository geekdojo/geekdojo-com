---
title: "Prove the correction works"
description: "Read the second review and decide which claims its evidence supports."
short: "Prove the fix"
layout: lesson
weight: 5
outputs: [HTML]
takeaway: "Good evidence names the fault, shows that the old check missed it and demonstrates that the new one catches it."
bridge: "If the team can bring you evidence like this, which decisions do you still want to make yourself?"
---

The trial team corrected how the test read the lines. They left the command alone. Now you need evidence that the new test catches what the old one missed.

## Read the second review

Here’s an excerpt from the independent reviewer’s report on the revised change.

> I tried five line-ending mistakes. The old helper let all five through and the new one catches all five. Two of them would print N42 on top of N17 on screen, so Maya would call the wrong driver first.

Those were deliberate faults in throwaway copies. On the unchanged command, the reviewer also checked the automated test run on the proposed revision. All eight tests ran and passed. None were skipped.

{{< choose "Which claim can you defend?" "The revised check caught all five faults the reviewer tried." "Yes. The same deliberate faults passed before the correction and failed after it. The real command still passed." "The new test catches every possible display problem." "Five examples tell us about those five mistakes. A different mistake could still slip through." >}}

For another example later, try [the CSV export that passed the wrong test](/developing-with-ai/articles/csv-review/).
