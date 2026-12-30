---
title: "Break the result on purpose"
description: "Change one thing in a simulation. See which test catches it, then put it back."
short: "Try a deliberate fault"
layout: lesson
weight: 2
outputs: [HTML]
takeaway: "You saw the right check pass, fail for the expected reason and pass again after you restored the result."
bridge: "So the test catches reversed lines. Could the program still be using the wrong rule to order deliveries?"
---

You now have two ways to test Maya’s list. One counts the lines. The other checks for `N17` followed by `N42`.

A useful test should complain when you introduce a mistake. Let’s make one in a simulation on this page. 

## Reverse just the order

Both tests start green. Predict which will fail, select **Reverse the lines**, then choose **Original order** to restore the result.

{{< test-order >}}

{{< reveal "What should change?" >}}
Reversing the lines leaves the count at two, so the first check still passes. The second fails because the first code is N42. Restore the order and both pass again.
{{< /reveal >}}

## Read a failure carefully

Now imagine an agent gives you this report from a throwaway copy of Dispatch.

> I reversed the lines and ran the tests. They failed. The command couldn’t start because I was in the wrong folder.

{{< choose "Did the agent prove the test catches the mistake?" "Yes. The test failed." "We never saw a list. The same failure could have happened with the right order." "No. Ask to see the actual comparison." "Right. The failure should show that the test expected N17 first and got N42. Then ask to see it pass once the original order is restored." >}}
