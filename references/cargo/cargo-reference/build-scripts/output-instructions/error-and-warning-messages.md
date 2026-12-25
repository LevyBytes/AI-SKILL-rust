# Messages to the user: `cargo::error` and `cargo::warning`

## `cargo::error=MESSAGE`

The `error` instruction tells Cargo to display an error after the build script
has finished running, and then fail the build.

 > [!NOTE]
 > Build script libraries should carefully consider if they want to
 > use `cargo::error` versus returning a `Result`. It may be better to return
 > a `Result`, and allow the caller to decide if the error is fatal or not.
 > The caller can then decide whether or not to display the `Err` variant
 > using `cargo::error`.

> **MSRV:** Respected as of 1.84

## `cargo::warning=MESSAGE`

The `warning` instruction tells Cargo to display a warning after the build
script has finished running. Warnings are only shown for `path` dependencies
(that is, those you're working on locally), so for example warnings printed
out in [crates.io](https://crates.io/) crates are not emitted by default, unless the build fails.
The `-vv` "very verbose" flag may be used to have Cargo display warnings for
all crates.

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#cargo-error).
