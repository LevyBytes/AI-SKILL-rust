# `std::sync::nonpoison` module

Module `std::sync::nonpoison`. Nightly-only: `sync_nonpoison`.

Non-poisoning synchronous locks.

The difference from the locks in the [`poison`](../poison/poison-module.md) module is that the locks in this module will not
become poisoned when a thread panics while holding a guard.

Source: [`nonpoison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison.rs).
