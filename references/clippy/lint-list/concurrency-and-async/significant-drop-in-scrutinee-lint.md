# `clippy::significant_drop_in_scrutinee` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.60.0.

Message: warns when a temporary of a type with a drop with a significant side-effect might have a surprising lifetime

## What it does

Checks for temporaries returned from function calls in a match scrutinee that have the
`clippy::has_significant_drop` attribute.

## Why is this bad?

The `clippy::has_significant_drop` attribute can be added to types whose Drop impls have
an important side-effect, such as unlocking a mutex, making it important for users to be
able to accurately understand their lifetimes. When a temporary is returned in a function
call in a match scrutinee, its lifetime lasts until the end of the match block, which may
be surprising.

For `Mutex`es this can lead to a deadlock. This happens when the match scrutinee uses a
function call that returns a `MutexGuard` and then tries to lock again in one of the match
arms. In that case the `MutexGuard` in the scrutinee will not be dropped until the end of
the match block and thus will not unlock.

## Example

```rust,ignore
# use std::sync::Mutex;
# struct State {}
# impl State {
#     fn foo(&self) -> bool {
#         true
#     }
#     fn bar(&self) {}
# }
let mutex = Mutex::new(State {});

match mutex.lock().unwrap().foo() {
    true => {
        mutex.lock().unwrap().bar(); // Deadlock!
    }
    false => {}
};

println!("All done!");
```

Use instead:

```rust,no_run
# use std::sync::Mutex;
# struct State {}
# impl State {
#     fn foo(&self) -> bool {
#         true
#     }
#     fn bar(&self) {}
# }
let mutex = Mutex::new(State {});

let is_foo = mutex.lock().unwrap().foo();
match is_foo {
    true => {
        mutex.lock().unwrap().bar();
    }
    false => {}
};

println!("All done!");
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L762).
