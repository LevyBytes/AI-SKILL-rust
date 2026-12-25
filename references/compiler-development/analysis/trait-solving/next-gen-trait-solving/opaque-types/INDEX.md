# Opaque types in the new solver

- Open when deciding whether a use reveals the hidden type or keeps the opaque type rigid. [New solver: defining and non-defining uses, anywhere in the scope](defining-and-non-defining-uses.md).
- Open when `normalizes-to` runs on an opaque type, or its item bounds are used as candidates. [New solver: opaques are alias types](opaques-are-alias-types.md).
- Open when an opaque type in its defining scope mentions placeholders, or its regions are constrained. [New solver: higher ranked opaque types and member constraints](placeholders-and-member-constraints.md).
- Open when a recursive function calls a method on its own `impl Future` before the hidden type is known. [New solver: calling methods on opaque types](calling-methods-on-opaque-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
