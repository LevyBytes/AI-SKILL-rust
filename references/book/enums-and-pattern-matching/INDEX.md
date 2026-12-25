# Enums and Pattern Matching

- Open when a value can only be one of a fixed set of kinds, such as IP address versions. [Enums and Pattern Matching: Defining an Enum](defining-an-enum.md).
- Open when writing `IpAddrKind::V4` and storing the kind next to its data in a struct. [Creating enum values and pairing them with structs](creating-enum-values-and-pairing-them.md).
- Open when each kind of value should carry its own fields without a separate struct. [Attaching data directly to enum variants](attaching-data-directly-to-enum-variants.md).
- Open when an enum such as `Message` mixes unit, struct and tuple variants, or needs an `impl` block. [Variants with different data and methods on enums](variants-with-different-data-and-methods.md).
- Open when a value may be absent and code from other languages would use null. [The `Option` Enum: Option in place of null values](option-in-place-of-null-values.md).
- Open when the compiler refuses to add an `i8` to an `Option<i8>`. [Why `Option<T>` is safer than null](why-option-t-is-safer-than-null.md).
- Open when returning a different value for each enum variant. [The `match` Control Flow Construct](the-match-control-flow-construct.md).
- Open when an arm needs the data stored inside the matched variant. [Patterns That Bind to Values in `match` arms](patterns-that-bind-to-values.md).
- Open when writing a function that changes the inside of `Some` and passes `None` through. [The `Option<T>` `match` Pattern: a match on `Option` that adds one](a-match-on-option-that-adds-one.md).
- Open when following step by step which arm runs for `Some(5)` and for `None`. [How the `Some` and `None` arms match](how-the-some-and-none-arms-match.md).
- Open when the compiler reports E0004, non-exhaustive patterns. [Matches Are Exhaustive](matches-are-exhaustive.md).
- Open when handling a few values specially and all others in one arm, with or without using the value. [Catch-All Patterns and the `_` Placeholder](catch-all-patterns-and-the-placeholder.md).
- Open when only one pattern matters and the `_ => ()` arm is noise. [Concise Control Flow with `if let` and `let...else`: Replacing a one-arm match with `if let`](replacing-a-one-arm-match-with-if-let.md).
- Open when the values that do not match also need code. [Adding `else` to `if let`](adding-else-to-if-let.md).
- Open when a function returns early when a value is missing and its main work drifts to the right. [Staying on the “Happy Path” with `let...else`: Early returns nested in `if let`](early-returns-nested-in-if-let.md).
- Open when binding from a pattern or leaving the function at once, without nesting. [Keeping the happy path with `let...else`](keeping-the-happy-path-with-let-else.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
