# `match` expressions

- Open when it matters whether the scrutinee is a place or a value, or when arms are switched with `#[cfg]`. [`match` expressions: how patterns are compared, and attributes on match arms](scrutinee-and-arms.md).
- Open when arms bind the same name in several alternatives, have different types, or are absent. [Bindings, or patterns and divergence in `match`](arm-bindings-type-and-divergence.md).
- Open when an arm has an `if` after its pattern, and moving, mutation or repeated evaluation in it matters. [Match guards](match-guards.md).
- Open when a guard joins several conditions or `let` patterns with `&&`. [Match guard chains](match-guard-chains.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
