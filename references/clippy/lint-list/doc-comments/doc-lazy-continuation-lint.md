# `clippy::doc_lazy_continuation` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.80.0.

Message: require every line of a paragraph to be indented and marked

## What it does

In CommonMark Markdown, the language used to write doc comments, a
paragraph nested within a list or block quote does not need any line
after the first one to be indented or marked. The specification calls
this a "lazy paragraph continuation."

## Why is this bad?

This is easy to write but hard to read. Lazy continuations makes
unintended markers hard to see, and make it harder to deduce the
document's intended structure.

## Example

This table is probably intended to have two rows,
but it does not. It has zero rows, and is followed by
a block quote.

```rust,no_run
/// Range | Description
/// ----- | -----------
/// >= 1  | fully opaque
/// < 1   | partially see-through
fn set_opacity(opacity: f32) {}
```

Fix it by escaping the marker:

```rust,no_run
/// Range | Description
/// ----- | -----------
/// \>= 1 | fully opaque
/// < 1   | partially see-through
fn set_opacity(opacity: f32) {}
```

This example is actually intended to be a list:

```rust,no_run
/// * Do nothing.
/// * Then do something. Whatever it is needs done,
/// it should be done right now.
# fn do_stuff() {}
```

Fix it by indenting the list contents:

```rust,no_run
/// * Do nothing.
/// * Then do something. Whatever it is needs done,
///   it should be done right now.
# fn do_stuff() {}
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L130).
