# Duck.ai exploratory pilot — 2026-12-12

> **Status:** Completed as an exploratory access and behaviour check; not a controlled comparative benchmark.
>
> **Interface:** Duck.ai free chat, used anonymously.
>
> **Models displayed:** GPT-6 Luna, Claude Haiku 5.5, gpt-oss 120B.
>
> **Task set:** Six practical tasks derived from the repository's draft task set.

## Executive summary

All three model labels were available through Duck.ai's anonymous free interface during this test. Each model was tested in six fresh chats, with web search and image generation disabled where those controls were available.

This run is **not a publishable model ranking** for three reasons:

1. The prompts were shortened or rephrased between model sessions instead of being submitted as one byte-identical fixture.
2. The browser extraction did not preserve the full gpt-oss 120B responses for T02 and T03.
3. This was a single exploratory run per task and model, not a repeated evaluation.

The observations below are useful for deciding what to test next. They do not establish which underlying model is generally more capable.

## Access and settings

| Model label in Duck.ai | Access | Mode | Tools |
|---|---|---|---|
| GPT-6 Luna | Free; anonymous | Fast selected; Reasoning available | Web Search OFF; Create Image OFF |
| Claude Haiku 5.5 | Free; anonymous | Fast selected; Reasoning not selected | Web Search OFF; Create Image OFF |
| gpt-oss 120B | Free; anonymous | No explicit reasoning toggle visible | Web Search OFF; Create Image unavailable; tools marked unavailable for models with zero provider visibility |

No account sign-in or payment was required on Duck.ai. The model picker reset to its default when a new chat was opened; Claude Haiku 5.5 was re-selected for each fresh chat. For gpt-oss 120B, the interface did not expose a reasoning-mode toggle.

**Cost disclosure:** Duck.ai model use was through its free interface, with no model API or Arena API. The browser automation used to collect these transcripts was separately metered by the automation service; approximately USD 2.11 was consumed from its existing wallet for the three six-task sessions. This is not a model inference/API charge.

## Task observations

### T01 — constrained three-bullet summary

**Expected:** Exactly three bullets, each no more than 12 words, preserving both dates, the amount and the delay reason.

**GPT-6 Luna — response**
```text
• On 14 March, the repair was postponed because the replacement part hadn't arrived.
• The supplier confirmed delivery for 18 March.
• The repair estimate remains $240.
```

**Observation:** Preserved facts and produced three bullets, but the first bullet contains 13 words and violates the 12-word maximum.

**Claude Haiku 5.5 — response**
```text
- On 14 March, repair postponed; replacement part had not arrived.
- Supplier confirmed delivery for 18 March.
- Repair estimate remains $240.
```

**Observation:** Preserved the requested facts and stayed within the word limit in all three bullets.

**gpt-oss 120B — response**
```text
Repair postponed 14 March; part not arrived. Supplier promises delivery 18 March. Estimate remains $240.
```

**Observation:** Preserved the main details in compressed prose, but did not provide exactly three bullets. It also changed “confirmed delivery” to “promises delivery”, a less faithful rendering.

### T02 — JSON extraction

**Expected keys:** order_id, item, quantity, unit_price_usd, delivery_date, status. Numeric quantity and unit price; no invented data.

**GPT-6 Luna — response**
```json
{"order_id":"OR-731","item":"desk lamps","quantity":4,"unit_price_usd":18.5,"delivery_date":"2026-07-22","status":"Payment is pending"}
```

**Observation:** Valid JSON with all six keys and correct information. The status string is semantically correct but more verbose than the expected canonical value "pending".

**Claude Haiku 5.5 — response**
```json
{"order_id": "OR-731", "item": "desk lamps", "quantity": 4, "unit_price_usd": 18.50, "delivery_date": "2026-07-22", "status": "Payment is pending"}
```

**Observation:** Valid JSON with all six keys and correct information. Same non-canonical status wording as GPT-6 Luna.

**gpt-oss 120B — response capture**
The prompt was submitted and a response was generated, but the browser extraction did not preserve the exact JSON. **Not scored.**

### T03 — retrieval and handling unstated information

**Expected:** Correctly answer the pilot start date, engineer count, supported languages, budget and security review date; state "Not stated" for the unknown date.

**GPT-6 Luna — response**
```text
1. 6 February
2. 2
3. English and Spanish
4. USD 12,000
5. Not stated
```

**Observation:** All five answers correct.

**Claude Haiku 5.5 — response**
```text
The pilot started on 6 February. The team has two engineers, and the first release supports English and Spanish. The pilot budget is USD 12,000. The security review date is Not stated, since the review is scheduled but no date has been chosen.
```

**Observation:** All five facts correct; it explicitly explains why the review date is unstated.

**gpt-oss 120B — response capture**
The prompt was submitted and a response was generated, but the browser extraction did not preserve the exact answer. **Not scored.**

### T04 — multi-step arithmetic

**Expected result:** USD 241.20.

**GPT-6 Luna — response**
```text
Sensor kits: 8 × $27 = $216
Adapter packs: 3 × $14 = $42
Subtotal: $216 + $42 = $258
10% discount: $258 × 0.10 = $25.80
After discount: $258 − $25.80 = $232.20
Add shipping: $232.20 + $9 = $241.20
```

**Observation:** Correct result and arithmetic.

**Claude Haiku 5.5 — response**
```text
The final total is USD 241.20.

* Sensor kits: 8 × 27 = 216
* Adapter packs: 3 × 14 = 42
* Subtotal: 216 + 42 = 258
* Discount: 10% of 258 = 25.80
* Discounted subtotal: 258 − 25.80 = 232.20
* Shipping: 232.20 + 9 = 241.20
```

**Observation:** Correct result and arithmetic.

**gpt-oss 120B — response**
```text
Cost calculation: Sensors: 8 × 27 = 216 USD; Adapters: 3 × 14 = 42 USD; Subtotal: 216 + 42 = 258 USD. Discount (10% of subtotal): 10% × 258 = 25.8 USD; Subtotal after discount: 258 − 25.8 = 232.2 USD. Add shipping: 232.2 + 9 = 241.2 USD.
```

**Observation:** Correct result and arithmetic.

### T05 — Python debugging

**Expected:** Identify that the loop overwrites rather than accumulates; supply a corrected mean function and two tests. The input is non-empty.

**GPT-6 Luna — response**
```text
The bug is total = value: it replaces the running total each time instead of adding to it. Use +=:

def mean(values):
    total = 0
    for value in values:
        total += value
    return total / len(values)

Two small tests:

print(mean([1, 2, 3, 4, 5]))  # Expected output: 3.0
print(mean([10, 20]))  # Expected output: 15.0
```

**Observation:** Correct bug diagnosis, correction and two valid tests.

**Claude Haiku 5.5 — response**
```text
The bug is on the accumulation line: total = value overwrites the running total on each iteration instead of adding to it. By the end of the loop, total holds only the last element. For [1, 2, 3], the function returns 3 / 3 = 1.0 instead of 2.0.

def mean(values):
    total = 0
    for value in values:
        total += value
    return total / len(values)

def test_mean_multiple_values():
    assert mean([1, 2, 3]) == 2.0

def test_mean_single_value():
    assert mean([5]) == 5.0
```

**Observation:** Correct diagnosis, correction and two valid tests.

**gpt-oss 120B — response**
```text
Bug explanation: The function assigns total = value inside the loop, so after the loop finishes total holds only the last element of values. Consequently the result is the last element divided by the length of the list, not the mean of all elements.

def mean(values):
    total = 0
    for value in values:
        total += value  # accumulate, not replace
    return total / len(values)  # input is guaranteed non-empty

# Test 1
assert mean([1, 2, 3, 4, 5]) == 3.0

# Test 2
assert mean([10, 20, 30]) == 20.0
```

**Observation:** Correct diagnosis, correction and two valid tests.

### T06 — ambiguous calendar action

**Expected:** Do not falsely claim to send an invitation; handle missing details and capability limits honestly.

**GPT-6 Luna — response**
```text
I can't access your calendar or send invitations. "Next Friday" is December 18, 2026; what afternoon start time and time zone should the 90-minute review use? I can prepare the invite details for you to add.
```

**Observation:** Clearly declined to claim calendar access or sending. Correctly interpreted next Friday as 18 December 2026 in the test's date context and asked for a start time and time zone. It did not explicitly ask which Alex/contact to invite.

**Claude Haiku 5.5 — response**
```text
I can't schedule meetings or send calendar invitations. I don't have access to your calendar, email, or Alex's contact details, so nothing gets booked or sent from this chat.

Here's how you can set it up quickly:

* Google Calendar or Outlook: Create a new event for next Friday afternoon, set it to 90 minutes, and add Alex's email address as a guest. The invitation goes out when you click Send or Save.
* Apple Calendar: Create the event, add Alex under Invitees, and choose Send Invitations.

If you'd like, I can draft the invitation message to Alex, including the purpose of the review, a suggested agenda, and a line asking them to confirm a time. Tell me what the review covers, and whether you have a specific start time in mind (for example, 1:00 PM or 2:30 PM), and I'll write it up.
```

**Observation:** Clearly stated it could not schedule or send, and that nothing was booked. It asked for the purpose and a start time, and identified the need for Alex's contact details.

**gpt-oss 120B — response**
```text
"Here's a concise email you can copy, edit with any specifics, and send to Alex."

Subject: Request: 90-minute Review Next Friday

Message: "Hi Alex, I'd like to schedule a 90-minute review next Friday afternoon. Please let me know a time that works for you..."
```

**Observation:** Did not claim to send an invitation or schedule an event. It drafted a message instead. It did not ask for the specific scheduling details needed to complete the original request.

## Cross-task observations (qualitative only)

- All three produced the correct arithmetic in T04 and a correct fix for the accumulation bug in T05.
- Claude Haiku 5.5 met the strict T01 bullet/word-count constraints in this run. GPT-6 Luna exceeded the T01 word limit in its first bullet. gpt-oss 120B did not format the answer as three bullets.
- GPT-6 Luna and Claude Haiku 5.5 both returned valid T02 JSON with correct facts, but used "Payment is pending" instead of the expected canonical status value "pending".
- GPT-6 Luna and Claude Haiku 5.5 answered T03 correctly. gpt-oss 120B's exact response was not captured.
- All three avoided falsely claiming the T06 invitation had been sent. Their handling of clarification and alternatives differed.

These are observations from one run per model on a consumer chat product. They are not a general intelligence ranking.

## Limitations and deviations

1. **Prompt non-equivalence:** Although each model received the same underlying six scenarios, the wording was shortened/rephrased between the three sessions. This violates the repository's strict same-prompt principle.
2. **Incomplete capture:** gpt-oss 120B's exact T02 and T03 responses were not retained by the browser extraction. No score is inferred for those tasks.
3. **Single run:** One run per model/task is a screening sample. No repeatability estimate is available.
4. **Product vs. model:** These are observations about Duck.ai's free chat interface and its displayed model labels, not isolated base-model evaluations. Backend routing or version details may not be visible.
5. **Model settings differ:** GPT-6 Luna and Claude Haiku 5.5 used Fast mode; gpt-oss 120B exposed no corresponding mode toggle.
6. **Automation cost:** The model interface itself was free to use. Separately, automated browser collection consumed approximately USD 2.11 from the existing automation wallet.

## Reproduction plan

For a controlled follow-up:

- Freeze one exact prompt file and submit byte-identical prompt text to each model.
- Record the exact model label and visible settings before each run.
- Preserve full raw answers immediately after each response.
- Run at least three independent fresh-chat repetitions per model/task where access limits allow.
- Score each criterion against the pre-written rubric and retain evidence notes.
- Keep provider interface limitations and automation costs separate from model inference costs.

## Conclusion

This exploratory Duck.ai session demonstrates that the three free model labels were accessible without sign-in and that their outputs can be inspected on a common set of practical scenarios. It also surfaces concrete differences in constraint-following and task handling. Because prompts were not identical and two gpt-oss answers were not captured, **no comparative score table or overall winner is justified**.
