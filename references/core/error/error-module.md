# `core::error` module: panics, `Result` and converting between them

## `core::error` module

Module `core::error`.

Stable since 1.81.0.

Interfaces for working with Errors.

## Error Handling In Rust

The Rust language provides two complementary systems for constructing /
representing, reporting, propagating, reacting to, and discarding errors.
These responsibilities are collectively known as "error handling." The
components of the first system, the panic runtime and interfaces, are most
commonly used to represent bugs that have been detected in your program. The
components of the second system, `Result`, the error traits, and user
defined types, are used to represent anticipated runtime failure modes of
your program.

### The Panic Interfaces

The following are the primary interfaces of the panic system and the
responsibilities they cover:

* [`panic!`](../macros/panic-macro-and-examples.md) and [`panic_any`](../../std/panic/panic-any-function.md) (Constructing, Propagated automatically)
* [`set_hook`](../../std/panic/set-hook-and-take-hook.md), [`take_hook`](../../std/panic/set-hook-and-take-hook.md), and [`PanicHookInfo`](../../std/panic/panic-hook-info-struct/panic-hook-info-struct.md) (Reporting)
* [`#[panic_handler]`](../../unsafe-rust/panic-handler.md) and [`PanicInfo`](../panic/panic-info-struct/panic-info-struct.md) (Reporting in no_std)
* [`catch_unwind`](../../std/panic/catch-unwind-function.md) and [`resume_unwind`](../../std/panic/resume-unwind-function.md) (Discarding, Propagating)

The following are the primary interfaces of the error system and the
responsibilities they cover:

* [`Result`](../result/result-enum/result-enum.md) (Propagating, Reacting)
* The [`Error`](error-trait/error-trait.md) trait (Reporting)
* User defined types (Constructing / Representing)
* [`match`](../../std/keywords/match-keyword.md) and [`downcast`](error-trait/error-trait.md) (Reacting)
* The question mark operator ([`?`](../result/the-question-mark-operator.md#the-question-mark-operator-)) (Propagating)
* The partially stable [`Try`](../ops/early-return/try-trait/try-trait.md) traits (Propagating, Constructing)
* [`Termination`](../../std/process/termination-trait.md) (Reporting)

### Converting Errors into Panics

The panic and error systems are not entirely distinct. Oftentimes errors
that are anticipated runtime failures in an API might instead represent bugs
to a caller. For these situations the standard library provides APIs for
constructing panics with an `Error` as its source.

* [`Result::unwrap`](../result/result-enum/unwrap.md)
* [`Result::expect`](../result/result-enum/expect.md)

These functions are equivalent, they either return the inner value if the
`Result` is `Ok` or panic if the `Result` is `Err` printing the inner error
as the source. The only difference between them is that with `expect` you
provide a panic error message to be printed alongside the source, whereas
`unwrap` has a default message indicating only that you unwrapped an `Err`.

Of the two, `expect` is generally preferred since its `msg` field allows you
to convey your intent and assumptions which makes tracking down the source
of a panic easier. `unwrap` on the other hand can still be a good fit in
situations where you can trivially show that a piece of code will never
panic, such as `"127.0.0.1".parse::<std::net::IpAddr>().unwrap()` or early
prototyping.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs).
