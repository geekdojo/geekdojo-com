---
title: "Try tomorrow’s first call"
description: "Check the three stories together and decide whether Maya can rely on the dashboard."
short: "Validate the feature"
layout: lesson
weight: 6
outputs: [HTML]
takeaway: "You can coordinate a feature when you can explain what ran together, why one story waited and what proved the whole thing worked."
bridge: "Maya can get straight to work. Now another dispatcher wants to use her settings."
---

List, Choose and Remember each passed their own checks. Now see how they work together.

## Follow one dispatcher

Imagine a test account that covers both depots and currently opens at South. Make North the starting depot. Visit South for five minutes, then sign out. The manager shows you this result after signing back in.

> **Current depot** · North  
> **First call** · S03

{{< dispatch "south" >}}

{{< choose "Would you accept the dashboard?" "Yes, the picker remembered North" "Look up S03. The heading says North but the list still shows a driver from South." "Hold it. The list is showing South." "Exactly. The tests checked the picker and list separately. The combined test must check both after sign-in." >}}

Describe the result you’d accept. The dashboard should say North **and** show N17 followed by N42. In the next unit, assume the team fixes this and Maya uses the list every morning.
