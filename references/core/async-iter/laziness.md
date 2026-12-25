# `std::async_iter`: laziness

## Laziness

Async iterators are *lazy*. This means that just creating an async iterator doesn't
_do_ a whole lot. Nothing really happens until you call `poll_next`. This is
sometimes a source of confusion when creating an async iterator solely for its side
effects. The compiler will warn us about this kind of behavior:

```text
warning: unused result that must be used: async iterators do nothing unless polled
```

Source: [`async_iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/async_iter/mod.rs).
