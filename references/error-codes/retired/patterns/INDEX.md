# Retired error codes: patterns

- Open when older compiler output shows E0001 for a match arm that the arms before it already cover. [Retired error code E0001: a match arm that can never be reached](e0001.md).
- Open when older compiler output shows E0002 for a `match` without arms on a type that has values. [Retired error code E0002: an empty `match` on a type that has values](e0002.md).
- Open when older compiler output shows E0162 for an `if let` whose pattern always matches. [Retired error code E0162: an irrefutable `if let` pattern](e0162.md).
- Open when older compiler output shows E0165 for a `while let` whose pattern always matches. [Retired error code E0165: an irrefutable `while let` pattern](e0165.md).
- Open when older compiler output shows E0297 for a `for` loop whose pattern, such as `Some(x)`, does not match every item. [Retired error code E0297: a refutable pattern in a `for` loop](e0297.md).
- Open when older compiler output shows E0009 for a pattern that binds one part by move and another by `ref`. [Retired error code E0009: by-move and by-reference bindings in one pattern](e0009.md).
- Open when older compiler output shows E0007 for a binding with `@` that would move the matched value into two places. [Retired error code E0007: a match arm that moves a value twice](e0007.md).
- Open when older compiler output shows E0303 for a sub-binding such as `ref x @ Some(ref y)`, which is allowed now. [Retired error code E0303: bindings after `@`](e0303.md).
- Open when older compiler output shows E0301 for a match guard that borrows the matched value mutably. [Retired error code E0301: a mutable borrow in a pattern guard](e0301.md).
- Open when older compiler output shows E0302 for a match guard that assigns to a variable. [Retired error code E0302: an assignment in a pattern guard](e0302.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
