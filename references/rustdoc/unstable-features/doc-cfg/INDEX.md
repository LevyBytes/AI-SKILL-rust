# `doc(cfg)`: showing where an item is available

- Open when pages should say that an item needs a feature or platform, automatically or by hand. [`#[doc(cfg(...))]` and `#[doc(auto_cfg)]`](doc-cfg-and-doc-auto-cfg.md).
- Open when a marker such as `unix` should not appear, for the crate or for one module. [`#[doc(auto_cfg(hide(...)))]`: leaving conditions out of the markers](hiding-cfgs-from-auto-cfg.md).
- Open when using `values(...)` and `any()` with `feature`, or combining `hide` and `show`. [Hiding all or some values of a cfg key](hiding-cfg-values.md).
- Open when a child module should display a marker that its parent turned off. [`#[doc(auto_cfg(show(...)))]`: showing a hidden condition again](doc-auto-cfg-show.md).
- Open when nested conditions are merged on a page, or a `pub use` shows only its own. [How cfg markers pass to child modules and re-exports](inheritance.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
