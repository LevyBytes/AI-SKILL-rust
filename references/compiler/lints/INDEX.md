# Lints and lint levels

- Open when a warning says that code was previously accepted and will become a hard error in a later release. [Lints: what they are, and future-incompatible lints](what-lints-are-and-future-incompatible-lints.md).
- Open when choosing the usual level for a lint and seeing what the compiler prints at each one. [Lint levels: allow, warn and deny](allow-warn-and-deny.md).
- Open when using `#[expect(...)]` in place of `#[allow(...)]`, or when its expectation is unfulfilled. [Expect: the lint level that reports when a lint no longer fires](expect.md).
- Open when code must not be able to silence a lint with its own attributes. [Force-warn and forbid: lint levels that cannot be lowered](force-warn-and-forbid.md).
- Open when deciding between an attribute, a compiler flag and a cap. [Configuring warning levels: the sources that set a lint level](places-that-set-a-lint-level.md).
- Open when passing `-A`, `-W`, `-D` or `-F` with several lints, and the order of the flags matters. [Setting lint levels via compiler flag](via-compiler-flag.md).
- Open when writing `#![warn(...)]`, `#[allow(...)]` or `#![deny(...)]` in source, with several lints or a `reason`. [Setting lint levels via an attribute](via-an-attribute.md).
- Open when warnings or denied lints of a dependency must not break or clutter a build. [Capping lints with `--cap-lints`](capping-lints.md).
- Open when an attribute and a flag disagree about a lint, or when `forbid`, `--force-warn` and groups interact. [Which lint level source wins](which-lint-level-source-wins.md).
- Open when enabling many lints by one name such as `unused` or `nonstandard-style`, or printing every lint with `rustc -W help`. [Lint groups and the lint listing](lint-groups-and-listing.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
