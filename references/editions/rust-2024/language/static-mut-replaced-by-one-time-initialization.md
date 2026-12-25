# Alternatives to `static mut`: OnceLock or LazyLock, and `no_std` one-time initialization

## OnceLock or LazyLock

If you are using a `static mut` because you need to do some one-time initialization that can't be `const`, you can instead reach for [`OnceLock`](../../../std/sync/once-lock-struct/once-lock-struct.md) or [`LazyLock`](../../../std/sync/lazy-lock-struct/lazy-lock-struct.md) instead.

```rust,edition2024
# use std::sync::LazyLock;
#
# struct GlobalState;
#
# impl GlobalState {
#     fn new() -> GlobalState {
#         GlobalState
#     }
#     fn example(&self) {}
# }

// Instead of some temporary or uninitialized type like:
//     static mut STATE: Option<GlobalState> = None;
// use this instead:
static STATE: LazyLock<GlobalState> = LazyLock::new(|| {
    GlobalState::new()
});

fn main() {
    STATE.example();
}
```

[`OnceLock`](../../../std/sync/once-lock-struct/once-lock-struct.md) is similar to [`LazyLock`](../../../std/sync/lazy-lock-struct/lazy-lock-struct.md), but can be used if you need to pass information into the constructor, which can work well with single initialization points (like `main`), or if the inputs are available wherever you access the global.

```rust,edition2024
# use std::sync::OnceLock;
#
# struct GlobalState;
#
# impl GlobalState {
#     fn new(verbose: bool) -> GlobalState {
#         GlobalState
#     }
#     fn example(&self) {}
# }
#
# struct Args {
#     verbose: bool
# }
# fn parse_arguments() -> Args {
#     Args { verbose: true }
# }

static STATE: OnceLock<GlobalState> = OnceLock::new();

fn main() {
    let args = parse_arguments();
    let state = GlobalState::new(args.verbose);
    let _ = STATE.set(state);
    // ...
    STATE.get().unwrap().example();
}
```

## `no_std` one-time initialization

This example is similar to [`OnceLock`](../../../std/sync/once-lock-struct/once-lock-struct.md) in that it provides one-time initialization of a global, but it does not require `std` which is useful in a `no_std` context. Assuming your target supports atomics, then you can use an atomic to check for the initialization of the global. The pattern might look something like this:

The full example is in [static-mut-replaced-by-one-time-initialization-example.rs](../../../../assets/editions/static-mut-replaced-by-one-time-initialization-example.rs), 44 lines. It is marked `edition2024` upstream.

This example assumes you can put some default value in the static before it is initialized (the const `default` constructor in this example). If that is not possible, consider using either [`MaybeUninit`](../../../core/mem/maybe-uninit-union/maybe-uninit-union.md), or dynamic trait dispatch (with a dummy type that implements a trait), or some other approach to have a default placeholder.

There are community-provided crates that can provide similar one-time initialization, such as the [`static-cell`](https://crates.io/crates/static_cell) crate (which supports targets that do not have atomics by using [`portable-atomic`](https://crates.io/crates/portable-atomic)).

Source: [`static-mut-references`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/static-mut-references.html#oncelock-or-lazylock).
