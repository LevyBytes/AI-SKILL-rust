# `tail_call_track_caller` lint (warn by default)

The `tail_call_track_caller` lint detects usage of `become` attempting to tail call
a function marked with `#[track_caller]`.

## Example

```rust
#![feature(explicit_tail_calls)]
#![expect(incomplete_features)]

#[track_caller]
fn f() {}

fn g() {
    become f();
}

g();
```

This will produce:

```text
warning: tail calling a function marked with `#[track_caller]` has no special effect
 --> lint_example.rs:9:12
  |
9 |     become f();
  |            ^^^
  |
  = note: `#[warn(tail_call_track_caller)]` on by default
```

## Explanation

Due to implementation details of tail calls and `#[track_caller]` attribute, calls to
functions marked with `#[track_caller]` cannot become tail calls. As such using `become`
is no different than a normal call (except for changes in drop order).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#tail-call-track-caller).
