# Implementing new language features: release channels, breaking and major changes

When you want to implement a new significant feature in the compiler,
you need to go through this process to make sure everything goes smoothly.

**NOTE: This section is for *language* features, not *library* features,
which use [a different process](../stability-attributes/unstable-stable-and-staged-api.md).**

See also [the Rust Language Design Team's procedures](https://lang-team.rust-lang.org/how_to/propose.html) for proposing changes to the language.

## New features

Rust has strong backwards-compatibility guarantees.
Thus, new features can't just be implemented directly in stable Rust.
Instead, we have 3 release channels: stable, beta, and nightly.
See [The Rust Book](../../../book/appendix/stability-without-stagnation.md) for more details on Rust’s train release model.

- **Stable**: this is the latest stable release for general usage.
- **Beta**: this is the next release (will be stable within 6 weeks).
- **Nightly**: follows the `main` branch of the repo.
  This is the only channel where unstable features are intended to be used,
  which happens via opt-in feature gates.

### Breaking changes

Breaking changes have a [dedicated section](../procedures-for-breaking-changes/when-and-how-to-break-code.md) in the dev-guide.

### Major changes

See ["What proposal approval do I need?"](https://forge.rust-lang.org/compiler/proposals-and-stabilization.html#what-proposalapproval-do-i-need)
For a definition of the terms there, see
["Proposals"](https://forge.rust-lang.org/compiler/proposals-and-stabilization.html#proposals).

**When in doubt, ask [on Zulip](https://rust-lang.zulipchat.com/#narrow/stream/131828-t-compiler).
It would be a shame to put a lot of work into a PR that ends up not getting merged!**

Source: [`implementing-new-features`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/implementing-new-features.md).
