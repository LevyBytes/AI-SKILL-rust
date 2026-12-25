# `-Z`: set unstable options

This flag will allow you to set unstable options of rustc. In order to set multiple options,
the -Z flag can be used multiple times. For example: `rustc -Z verbose-internals -Z time-passes`.
Specifying options with -Z is only available on nightly. To view all available options
run: `rustc -Z help`, or see [The Unstable Book](../../unstable-features/the-unstable-book.md).

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html#-z-set-unstable-options).
