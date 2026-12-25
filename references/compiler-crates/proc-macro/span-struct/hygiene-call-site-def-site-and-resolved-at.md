# `Span`: name resolution with `call_site`, `def_site`, `mixed_site`, `resolved_at` and `located_at`

## `def_site`

```rust
pub fn def_site() -> Span
```

`impl Span`. Nightly-only: `proc_macro_def_site`.

A span that resolves at the macro definition site.

## `call_site`

```rust
pub fn call_site() -> Span
```

`impl Span`. Stable since 1.29.0.

The span of the invocation of the current procedural macro.
Identifiers created with this span will be resolved as if they were written
directly at the macro call location (call-site hygiene) and other code
at the macro call site will be able to refer to them as well.

## `mixed_site`

```rust
pub fn mixed_site() -> Span
```

`impl Span`. Stable since 1.45.0.

A span that represents `macro_rules` hygiene, and sometimes resolves at the macro
definition site (local variables, labels, `$crate`) and sometimes at the macro
call site (everything else).
The span location is taken from the call-site.

## `resolved_at`

```rust
pub fn resolved_at(&self, other: Span) -> Span
```

`impl Span`. Stable since 1.45.0.

Creates a new span with the same line/column information as `self` but
that resolves symbols as though it were at `other`.

## `located_at`

```rust
pub fn located_at(&self, other: Span) -> Span
```

`impl Span`. Stable since 1.45.0.

Creates a new span with the same name resolution behavior as `self` but
with the line/column information of `other`.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L623).
