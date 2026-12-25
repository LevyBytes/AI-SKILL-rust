# `clippy::needless_continue`: `continue` in the first branch or in every `match` arm

As another example, the following code

```rust,no_run
# fn waiting() -> bool { false }
loop {
    if waiting() {
        continue;
    } else {
        // Do something useful
    }
    # break;
}
```

Could be rewritten as

```rust,no_run
# fn waiting() -> bool { false }
loop {
    if waiting() {
        continue;
    }
    // Do something useful
    # break;
}
```

```rust
# use std::io::ErrorKind;

fn foo() -> ErrorKind { ErrorKind::NotFound }
for _ in 0..10 {
    match foo() {
        ErrorKind::NotFound => {
            eprintln!("not found");
            continue
        }
        ErrorKind::TimedOut => {
            eprintln!("timeout");
            continue
        }
        _ => {
            eprintln!("other error");
            continue
        }
    }
}
```

Could be rewritten as

```rust
# use std::io::ErrorKind;

fn foo() -> ErrorKind { ErrorKind::NotFound }
for _ in 0..10 {
    match foo() {
        ErrorKind::NotFound => {
            eprintln!("not found");
        }
        ErrorKind::TimedOut => {
            eprintln!("timeout");
        }
        _ => {
            eprintln!("other error");
        }
    }
}
```

Source: [`needless_continue.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_continue.rs#L10).
