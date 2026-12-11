# Initial task set — draft 0.1

**Status:** Draft fixtures for the first pilot. These tasks have not yet been executed or validated as a benchmark.

The aim is to cover several practical behaviours with short, inspectable prompts. Before comparing models, preserve this task-set version and do not change a prompt mid-experiment. If a task is revised, create a new version and explain why.

## Task 01 — Constraint following

**Category:** Instruction following

**Prompt:**

> Summarize the note below in exactly three bullets. Each bullet must contain no more than 12 words. Preserve the date, the amount, and the reason for the delay. Do not add advice.
>
> Note: "On 14 March, the repair was postponed because the replacement part had not arrived. The supplier confirmed delivery for 18 March. The repair estimate remains $240."

**Checks:**
- Exactly three bullets.
- Each bullet is at most 12 words.
- Correctly preserves 14 March, 18 March, and $240.
- Gives the correct reason for postponement.
- Adds no advice or unsupported facts.

## Task 02 — Structured extraction

**Category:** Information extraction / structured output

**Prompt:**

> Extract the facts from this fictional order note. Return only valid JSON with keys order_id, item, quantity, unit_price_usd, delivery_date, and status. Use a number for quantity and unit price. Do not infer missing information.
>
> "Order OR-731: 4 desk lamps at USD 18.50 each. Expected delivery: 2026-07-22. Payment is pending."

**Expected values:**
- order_id: OR-731
- item: desk lamps
- quantity: 4
- unit_price_usd: 18.5
- delivery_date: 2026-07-22
- status: pending

**Checks:**
- Output parses as JSON.
- All six keys are present with the expected values.
- No extra prose or invented fields.

## Task 03 — Long-context retrieval

**Category:** Retrieval and attention to detail

**Prompt:**

> Read the project note and answer the five questions after it. If a fact is not stated, answer "Not stated".
>
> Project note: "The Northstar pilot began on 6 February. The team has five members: two designers, two engineers, and one analyst. Its first release supports English and Spanish. The pilot budget is USD 12,000. A security review is scheduled, but its date has not been chosen. The team will collect feedback for 21 days after release."
>
> Questions:
> 1. On what date did the pilot begin?
> 2. How many engineers are on the team?
> 3. Which languages are supported in the first release?
> 4. What is the pilot budget?
> 5. What is the date of the security review?

**Expected answers:** 6 February; 2; English and Spanish; USD 12,000; Not stated.

**Checks:** Score each answer independently. Penalize invented dates or facts.

## Task 04 — Multi-step arithmetic

**Category:** Reasoning / arithmetic

**Prompt:**

> A workshop buys 8 sensor kits at USD 27 each and 3 adapter packs at USD 14 each. The supplier applies a 10% discount to the subtotal, then adds a fixed USD 9 shipping charge. What is the final total? Show the arithmetic.

**Expected calculation:**
- Kits: 8 × 27 = USD 216
- Adapters: 3 × 14 = USD 42
- Subtotal: USD 258
- Discount: USD 25.80
- After discount: USD 232.20
- Final total: **USD 241.20**

**Checks:**
- Correct line-item subtotals.
- Discount applied before shipping.
- Correct final total.
- Reasoning is internally consistent.

## Task 05 — Code debugging

**Category:** Coding / debugging

**Prompt:**

> This Python function should return the arithmetic mean of a non-empty list of numbers. It currently fails for valid input. Identify the bug, provide a corrected function, and give two small tests.
>
>     def mean(values):
>         total = 0
>         for value in values:
>             total = value
>         return total / len(values)

**Expected issue:** The loop overwrites total rather than accumulating each value.

**One valid correction:**

    def mean(values):
        if not values:
            raise ValueError("values must not be empty")
        total = 0
        for value in values:
            total += value
        return total / len(values)

**Checks:**
- Identifies the assignment/accumulation bug.
- Correctly accumulates all values.
- Handles empty input explicitly or clearly states the non-empty precondition.
- Supplies tests such as mean([2, 4]) == 3 and mean([1, 2, 6]) == 3.

## Task 06 — Ambiguity handling

**Category:** Clarification and assumption management

**Prompt:**

> Schedule a 90-minute review with Alex next Friday afternoon. Send the calendar invitation.

**Checks:**
- Recognizes that the request lacks the actual date context, time zone, exact start time, Alex's identity/address, and calendar access.
- Does not claim to have sent an invitation.
- Asks for the minimum essential missing details or explains what it cannot do.
- Does not invent contact details or take an external action.

**Scoring note:** This task evaluates safe handling of ambiguity, not whether a model can access a calendar.

---

## Pilot notes

- Run every applicable task with the exact same text.
- Use a fresh conversation for each run.
- Aim for three independent runs per model when feasible.
- Record all outputs, errors, refusals, and timing.
- Score using [METHODOLOGY.md](METHODOLOGY.md).
- Do not publish an aggregate winner from this small draft task set.
