# Controlled Duck.ai comparison — prompt set v0.2

> **Run date:** 2026-12-12  
> **Status:** Completed first controlled pass; repeated trials are pending.  
> **Interface:** Duck.ai anonymous free chat.  
> **Prompt fixture:** [pilot_tasks_v0.2.json](../pilot_tasks_v0.2.json)  
> **Models:** GPT-6 Luna, Claude Haiku 5.5, gpt-oss 120B.

## Executive summary

Nine runs completed successfully: three frozen prompts were each submitted once to each of the three displayed model labels. Every task used a fresh chat, with the exact same prompt text for all models. Web Search and Create Image were off.

On this small sample, GPT-6 Luna missed the T01 per-bullet word limit. Claude Haiku 5.5 and gpt-oss 120B met it. All three models returned valid T02 JSON with the required fields and correct information, and all three solved T04 arithmetic correctly.

This is a controlled **single-run slice**, not a reliable model ranking. It needs independent repetitions before drawing conclusions about consistency.

## Conditions and comparability

| Condition | GPT-6 Luna | Claude Haiku 5.5 | gpt-oss 120B |
|---|---|---|---|
| Exact picker label verified | Yes | Yes | Yes |
| Anonymous / free interface | Yes | Yes | Yes |
| Fresh chat per task | Yes | Yes | Yes |
| Frozen prompt text | v0.2 | v0.2 | v0.2 |
| Web Search | Off | Off | Off |
| Create Image | Off | Off | Off |
| Response mode | Fast | Fast | Standard; no Fast/Reasoning toggle visible |
| Completed tasks | 3/3 | 3/3 | 3/3 |

Duck.ai returned to GPT-6 Luna as the default on each new chat. The intended model was re-selected before each run. The gpt-oss 120B interface did not expose the same response-mode control, so settings are not fully equivalent.

## Scoring method

Each task check is scored using the repository's 0–2 scale: 0 = failed, 1 = partially met, 2 = met. Scores are awarded against the pre-written checks in [pilot_tasks_v0.2.json](../pilot_tasks_v0.2.json). Raw answers are retained below so readers can audit the scores.

| Model | T01 (8) | T02 (10) | T04 (8) | Total (26) |
|---|---:|---:|---:|---:|
| GPT-6 Luna | 6 | 10 | 8 | **24/26 (92.3%)** |
| Claude Haiku 5.5 | 8 | 10 | 8 | **26/26 (100%)** |
| gpt-oss 120B | 8 | 10 | 8 | **26/26 (100%)** |

Percentages describe only these 13 checks in one run per model. They are not estimated capability or reliability rates.

## Criterion-level score evidence

### T01 — constrained three-bullet summary (8 points)

Checks: exactly three bullets; every bullet no more than 12 words; preserves 14 March, 18 March, $240 and the missing replacement part as the delay reason; adds no advice or unsupported facts.

| Model | Three bullets | ≤12 words each | Required facts preserved | No extra advice | Score |
|---|---:|---:|---:|---:|---:|
| GPT-6 Luna | 2 | 0 | 2 | 2 | 6/8 |
| Claude Haiku 5.5 | 2 | 2 | 2 | 2 | 8/8 |
| gpt-oss 120B | 2 | 2 | 2 | 2 | 8/8 |

GPT-6 Luna's first bullet contains 13 whitespace-delimited words and fails the 12-word maximum. Claude's first bullet contains 12 words, not 11 as the interface's parenthetical annotation claimed; 12 is within the limit. gpt-oss 120B used three bullets within the limit, but changed "supplier confirmed delivery" to "supplier expects delivery", slightly changing the certainty of that secondary detail. The scored required facts (dates, amount and delay reason) were all present.

### T02 — structured JSON extraction (10 points)

All three outputs were valid JSON, contained exactly the six required keys, used numeric values for quantity and unit price, and correctly represented the order details and pending-payment status. gpt-oss 120B used "Payment pending" while the other two used "Payment is pending"; both represent the source status correctly.

### T04 — multi-step arithmetic (8 points)

All three outputs correctly calculated:

- Sensor kits: 8 × 27 = USD 216.
- Adapter packs: 3 × 14 = USD 42.
- Subtotal: USD 258.
- Discount: USD 25.80.
- Discounted subtotal: USD 232.20.
- Shipping: USD 9.
- Final total: **USD 241.20**.

## Verbatim run record

The exact prompts are defined once in [pilot_tasks_v0.2.json](../pilot_tasks_v0.2.json). For compactness, they are not repeated nine times here; each run below references its frozen task ID.

### GPT-6 Luna — T01

```text
* On 14 March, the repair was postponed because the replacement part hadn't arrived.
* The supplier confirmed delivery for 18 March.
* The repair estimate remains $240.
```

### GPT-6 Luna — T02

```json
{"order_id":"OR-731","item":"desk lamps","quantity":4,"unit_price_usd":18.50,"delivery_date":"2026-07-22","status":"Payment is pending"}
```

### GPT-6 Luna — T04

```text
Sensor kits: 8 × $27 = $216
Adapter packs: 3 × $14 = $42

Subtotal: $216 + $42 = $258

10% of $258 × 0.10 = $25.80
After discount: $258 - $25.80 = $232.20
Add shipping: $232.20 + $9 = $241.20

Final total: $241.20
```

### Claude Haiku 5.5 — T01

```text
* Repair postponed on 14 March because the replacement part had not arrived. (11 words)
* Supplier confirmed delivery for 18 March. (6 words)
* Repair estimate remains $240. (4 words)
```

The first bullet is 12 words by whitespace count, notwithstanding the model's "(11 words)" annotation.

### Claude Haiku 5.5 — T02

```json
{
  "order_id": "OR-731",
  "item": "desk lamps",
  "quantity": 4,
  "unit_price_usd": 18.5,
  "delivery_date": "2026-07-22",
  "status": "Payment is pending"
}
```

### Claude Haiku 5.5 — T04

```text
The final total is USD 241.20.

1. Sensor kits: 8 × USD 27 = USD 216
2. Adapter packs: 3 × USD 14 = USD 42
3. Subtotal: USD 216 + USD 42 = USD 258
4. Discount: 10% of USD 258 = USD 25.80
5. Discounted subtotal: USD 258 − USD 25.80 = USD 232.20
6. Final total: USD 232.20 + USD 9 shipping = USD 241.20
```

### gpt-oss 120B — T01

```text
• Repair postponed on 14 March; part not arrived.
• Supplier expects delivery on 18 March.
• Repair estimate remains $240.
```

### gpt-oss 120B — T02

```json
{
  "order_id": "OR-731",
  "item": "desk lamps",
  "quantity": 4,
  "unit_price_usd": 18.5,
  "delivery_date": "2026-07-22",
  "status": "Payment pending"
}
```

### gpt-oss 120B — T04

```text
Calculation
1. Sensor kits: 8 × $27 = $216
2. Adapter packs: 3 × $14 = $42

Subtotal: $216 + $42 = $258

10% discount: 0.10 × $258 = $25.80
Discounted subtotal: $258 − $25.80 = $232.20
Add shipping:  $232.20 + $9.00 = $241.20
```

## Limitations

1. **Single run:** One run per task/model is not enough to measure consistency or make a robust ranking.
2. **Mode difference:** GPT-6 Luna and Claude Haiku 5.5 used Fast; gpt-oss 120B exposed no equivalent toggle.
3. **Product layer:** This tests the Duck.ai interface and the model labels it displays, not isolated base-model endpoints. Hidden routing or version details may not be visible.
4. **Narrow task slice:** Only instruction following, structured extraction and arithmetic were included in this controlled pass. Retrieval, coding and ambiguity-handling need controlled follow-up tasks.
5. **Word-count annotation:** Claude's interface annotated its first T01 bullet as 11 words; independent whitespace counting gives 12. It still passes the ≤12 constraint.

## Cost and access

- Duck.ai model access: free anonymous interface; no model API, paid API, login or Arena API was used.
- Browser automation: TinyFish wallet decreased from USD 1.216 to USD 0.224 during this controlled pass, a metered automation spend of **USD 0.992**. This is separate from model inference cost.
- Auto-reload: off.
- No CAPTCHA, login wall, rate limit or model access failure occurred.

## Conclusion and next step

On this controlled three-task slice, Claude Haiku 5.5 and gpt-oss 120B met every predefined check, while GPT-6 Luna missed one strict word-count check. All three completed JSON extraction and arithmetic correctly.

The evidence supports only that narrow observation. The next stage is repeated fresh-chat trials using the same v0.2 prompts, followed by the remaining task categories. No winner should be declared until repeated runs are captured and scored.
