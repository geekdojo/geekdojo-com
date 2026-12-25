---
title: "The CSV fix that passed the wrong test"
description: "A merchant’s name contains a comma. An agent fixes the extra column by deleting the comma. Would your test flag the lost data?"
kicker: "Worked example · Independent review"
layout: reading
outputs: [HTML]
---

Imagine downloading your expenses. You expect the date, merchant and amount. The name on the receipt is **Market, East**. When you open the export, the amount appears in a fourth column.

## Compare the proposed fixes

A comma usually separates fields in a CSV file. Try both fixes below. The first check counts the fields. The second compares every field with the receipt. The single quotes around each result show exactly where its value starts and ends.

{{< csv-example >}}

**Drop comma** would let the expense through a three-column import. A search for the merchant’s original name could still miss that purchase. **Quote name** keeps the punctuation and tells the reader which comma belongs inside the field.

## Reproduce the result

You can run this in Python 3 without installing Geekdojo AI OS. For each row, the two answers tell you whether the column count matches and whether the values survived.

```python
import csv

expected = ["2026-12-01", "Market, East", "12.50"]
for row in [
    '2026-12-01,Market, East,12.50',
    '2026-12-01,"Market East",12.50',
    '2026-12-01,"Market, East",12.50',
]:
    actual = next(csv.reader([row]))
    print(len(actual) == 3, actual == expected)
```

You should get `False False`, then `True False`, then `True True`. That middle result is the reason to keep the stronger test.

## Check the exporter itself

Those three rows tell you how a reader handles prepared input. A customer clicks Download. The test needs to exercise the code behind that button, too.

In a trusted checkout of the [starter](https://github.com/geekdojo/geekdojo-ai-os-template), run the following commands separately with Python 3.10 or newer. The first should fail because the merchant splits in two. The second uses Python’s CSV writer and reads four expenses back, including a name with quotes and one with a line break.

```sh
python3 .ai-os/examples/expense.py --broken
python3 .ai-os/examples/expense.py
```

The [optional regression check](https://github.com/geekdojo/geekdojo-ai-os-template/tree/main/.ai-os/recipes) checks for that specific failure and then verifies the corrected output independently. A crash would also make the command fail. It wouldn’t tell you the test can spot a damaged name.

## Take it back to your project

Choose a value your users rely on. Go through the real export path and open the downloaded file with an independent reader. Compare the result with the original value. In a disposable copy, deliberately damage the value while keeping the field count correct. If the check still passes, you’ve found a gap.

[Return to chapter 4 to decide what the reviewer can sign off on.](/developing-with-ai/adoption/independent-review/)
