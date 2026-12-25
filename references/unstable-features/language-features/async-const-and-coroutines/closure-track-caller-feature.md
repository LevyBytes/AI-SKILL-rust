# `closure_track_caller` language feature

The tracking issue for this feature is: [#87417](https://github.com/rust-lang/rust/issues/87417)

------------------------

Allows using the `#[track_caller]` attribute on closures and coroutines.
Calls made to the closure or coroutine will have caller information
available through `std::panic::Location::caller()`, just like using
`#[track_caller]` on a function.

Source: [`closure-track-caller`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/closure-track-caller.html).
