# Macro follow-set ambiguity formal specification

- Open when starting on the formal rules for `macro_rules` matchers and terms such as token tree, separator or complex fragment need a definition. [Macro follow-set ambiguity: purpose, definitions and conventions](purpose-definitions-and-conventions.md).
- Open when a matcher is rejected and the three formal conditions on repetitions and following tokens must be checked. [The matcher invariants a `macro_rules` rule must meet](the-matcher-invariants.md).
- Open when the idea behind the token sets of a macro matcher is enough and the inductive definitions are too much detail. [FIRST and FOLLOW, informally](first-and-follow-informally.md).
- Open when computing by hand which tokens can begin or end a macro matcher, including matchers with repetitions. [FIRST, LAST: the formal inductive definitions](first-and-last-definitions.md).
- Open when a computed token set for a macro matcher should be compared with worked cases such as `$($d:ident)*`. [Examples of FIRST and LAST](examples-of-first-and-last.md).
- Open when the exact set of tokens that may follow `$x:ty`, `$x:expr`, `$x:pat` or `$x:path` in a matcher is needed. [FOLLOW(M): the tokens allowed after each fragment specifier](follow-m.md).
- Open when a `macro_rules` matcher seems ambiguous and a worked argument for why similar ones pass or fail helps. [Examples of valid and invalid matchers](examples-of-valid-and-invalid-matchers.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
