# Keyword `become`: drop order and tail call requirements

For this reason, `become` also changes the drop order, such that locals are
dropped *before* evaluating the call.

In order to guarantee that the compiler can perform a tail call, `become`
currently has these requirements:

1. callee and caller must have the same ABI, arguments, and return type
2. callee and caller must not have varargs
3. caller must not be marked with `#[track_caller]`
   - callee is allowed to be marked with `#[track_caller]` as otherwise
     adding `#[track_caller]` would be a breaking change. if callee is
     marked with `#[track_caller]` a tail call is not guaranteed.
4. callee and caller cannot be a closure
   (unless it's coerced to a function pointer)

It is possible to tail-call a function pointer:

```rust,ignore-wasm
#![feature(explicit_tail_calls)]
#![expect(incomplete_features)]

#[derive(Copy, Clone)]
enum Inst { Inc, Dec }

fn dispatch(stream: &[Inst], state: u32) -> u32 {
    const TABLE: &[fn(&[Inst], u32) -> u32] = &[increment, decrement];
    match stream {
        [inst, rest @ ..] => become TABLE[*inst as usize](rest, state),
        [] => state,
    }
}

fn increment(stream: &[Inst], state: u32) -> u32 {
    become dispatch(stream, state + 1)
}

fn decrement(stream: &[Inst], state: u32) -> u32 {
    become dispatch(stream, state - 1)
}

let program = &[Inst::Inc, Inst::Inc, Inst::Dec, Inst::Inc];
assert_eq!(dispatch(program, 0), 2);
```

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1277).
