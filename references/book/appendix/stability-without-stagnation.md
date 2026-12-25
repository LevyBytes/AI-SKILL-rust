# Appendix G: How Rust Is Made: Stability Without Stagnation and Maintenance Time

This appendix is about how Rust is made and how that affects you as a Rust
developer.

## Stability Without Stagnation

As a language, Rust cares a _lot_ about the stability of your code. We want
Rust to be a rock-solid foundation you can build on, and if things were
constantly changing, that would be impossible. At the same time, if we can’t
experiment with new features, we may not find out important flaws until after
their release, when we can no longer change things.

Our solution to this problem is what we call “stability without stagnation”,
and our guiding principle is this: you should never have to fear upgrading to a
new version of stable Rust. Each upgrade should be painless, but should also
bring you new features, fewer bugs, and faster compile times.

## Maintenance time

The Rust project supports the most recent stable version. When a new stable
version is released, the old version reaches its end of life (EOL). This means
each version is supported for six weeks.

Source: [`appendix-07`](https://doc.rust-lang.org/1.100.1/book/appendix-07-nightly-rust.html).
