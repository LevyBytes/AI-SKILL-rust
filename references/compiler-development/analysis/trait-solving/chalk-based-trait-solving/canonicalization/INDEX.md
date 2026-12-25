# Canonicalization

- Open when turning `?A: Foo<'static, ?B>` into a form with numbered variables and `for<T,L,T>`. [Canonicalization: isolating variables and canonicalizing the query](canonicalizing-the-query.md).
- Open when a fresh inference context instantiates the canonical form and tries to solve it. [Executing the canonical query](executing-the-query.md).
- Open when certainty, `var_values` and region constraints are packed into a reusable answer. [Canonicalizing the query result](canonicalizing-the-query-result.md).
- Open when an answer is unified with the caller's original variables. [Processing the canonicalized query result](processing-the-query-result.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
