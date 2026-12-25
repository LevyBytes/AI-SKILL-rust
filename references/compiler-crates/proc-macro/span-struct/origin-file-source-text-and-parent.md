# `Span`: origin with `file`, `local_file`, `source_text`, `parent` and `source`

## `file`

```rust
pub fn file(&self) -> String
```

`impl Span`. Stable since 1.88.0.

The path to the source file in which this span occurs, for display purposes.

This might not correspond to a valid file system path.
It might be remapped (e.g. `"/src/lib.rs"`) or an artificial path (e.g. `"<command line>"`).

## `local_file`

```rust
pub fn local_file(&self) -> Option<PathBuf>
```

`impl Span`. Stable since 1.88.0.

The path to the source file in which this span occurs on the local file system.

This is the actual path on disk. It is unaffected by path remapping.

This path should not be embedded in the output of the macro; prefer `file()` instead.

## `source_text`

```rust
pub fn source_text(&self) -> Option<String>
```

`impl Span`. Stable since 1.66.0.

Returns the source text behind a span. This preserves the original source
code, including spaces and comments. It only returns a result if the span
corresponds to real source code.

Note: The observable result of a macro should only rely on the tokens and
not on this source text. The result of this function is a best effort to
be used for diagnostics only.

## `parent`

```rust
pub fn parent(&self) -> Option<Span>
```

`impl Span`. Nightly-only: `proc_macro_span`.

The `Span` for the tokens in the previous macro expansion from which
`self` was generated from, if any.

## `source`

```rust
pub fn source(&self) -> Span
```

`impl Span`. Nightly-only: `proc_macro_span`.

The span for the origin source code that `self` was generated from. If
this `Span` wasn't generated from other macro expansions then the return
value is the same as `*self`.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L699).
