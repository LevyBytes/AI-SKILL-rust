# Pattern and exhaustiveness checking

- Open when asking how the compiler decides that a match arm is redundant or a match is not exhaustive. [Pattern usefulness and the `rustc_pattern_analysis` crate](pattern-usefulness.md).
- Open when tracing the check for `if let`, `let else`, plain `let` or function arguments. [Where exhaustiveness checking happens](where-exhaustiveness-is-checked.md).
- Open when integer ranges, wildcards or slice patterns are broken into constructor sets during the check. [Constructors: fields, grouping and splitting](constructors-fields-and-splitting.md).
- Open when a match on an empty enum, or on a place that may hold invalid data, keeps or loses an arm. [Usefulness vs reachability in the presence of empty types](usefulness-vs-reachability-and-empty-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
