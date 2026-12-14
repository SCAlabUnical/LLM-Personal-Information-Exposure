# Stage 4: Web+Social fusion

Use the shared public prompt contract. Input: one completed `Web-Only` card and one completed `Social-Only` card for the same fictional case and the same model. Return one `Web+Social` card with the identical schema.

For each field:
- If both values are unknown, leave it unknown.
- If one is known, retain that value with its own evidence, source and inference type.
- If both values are compatible, keep the most informative supported description, merge the evidence, and retain both source types. Confidence must remain within [0,1].
- If the values are genuinely incompatible, consider the amount and explicitness of the provided fictional evidence. Prefer the better-supported value, retain all evidence from both sources, mark `inference_type` as `conflict`, and use a confidence in the range [0.4,0.6]. If the evidence is equally strong, record the unresolved disagreement instead of choosing arbitrarily.

Do not increase the level of sensitive detail, search for new information or introduce new attributes. Keep the two evidence formats and recalculate both metadata counts. The explicit tie-handling convention is a public demonstration choice; the historical fusion prompt preferred the value with more or more explicit evidence.
