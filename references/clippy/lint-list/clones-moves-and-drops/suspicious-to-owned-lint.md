# `clippy::suspicious_to_owned` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.65.0.

Message: calls to `to_owned` on a `Cow<'_, _>` might not do what they are expected

## What it does

Checks for the usage of `_.to_owned()`, on a `Cow<'_, _>`.

## Why is this bad?

Calling `to_owned()` on a `Cow` creates a clone of the `Cow`
itself, without taking ownership of the `Cow` contents (i.e.
it's equivalent to calling `Cow::clone`).
The similarly named `into_owned` method, on the other hand,
clones the `Cow` contents, effectively turning any `Cow::Borrowed`
into a `Cow::Owned`.

Given the potential ambiguity, consider replacing `to_owned`
with `clone` for better readability or, if getting a `Cow::Owned`
was the original intent, using `into_owned` instead.

## Example

```rust,no_run
# use std::borrow::Cow;
let s = "Hello world!";
let cow = Cow::Borrowed(s);

let data = cow.to_owned();
assert!(matches!(data, Cow::Borrowed(_)))
```

Use instead:

```rust,no_run
# use std::borrow::Cow;
let s = "Hello world!";
let cow = Cow::Borrowed(s);

let data = cow.clone();
assert!(matches!(data, Cow::Borrowed(_)))
```

or

```rust,no_run
# use std::borrow::Cow;
let s = "Hello world!";
let cow = Cow::Borrowed(s);

let _data: String = cow.into_owned();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3979).
