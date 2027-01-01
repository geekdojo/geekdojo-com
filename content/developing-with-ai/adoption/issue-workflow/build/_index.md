---
title: "Watch a test fail, then pass"
description: "Follow one check from the missing command to a working application."
layout: lesson
short: "Read the test results"
weight: 5
outputs: [HTML]
takeaway: "A useful test can show the original failure and confirm that the new behavior fixes it."
bridge: "The agent says the command works. What happens when you sit down at Maya’s keyboard?"
---

A test is a check you can repeat. The agent plans to run Maya’s command twice. First, before the change, it should fail because the command is missing. After the change, the same check should pass.

## Read two reports

**Report A**

> Before — no command found. After — N17 then N42, as expected.

**Report B**

> Before — no tests ran. After — no tests ran. No failures.

{{< choose "Which report gives you evidence the change worked?" "Report A" "Yes. The same check caught the missing command and then saw the expected list." "Report B" "Nothing tried to read the list. Zero failures tells you very little if zero checks ran." >}}

That sequence is one way to show a test can detect the problem it’s meant to catch.
