# Hiding all or some values of a cfg key

So now, if you want to forbid all values for a key, but allow the key itself, you can do:

```rust,ignore (nightly)
#[doc(auto_cfg(
    hide(feature, values(any())), // We completely hide "feature".
    show(feature), // We show again "feature" (but not any value).
))]
```

If the previous example, both `#[cfg(feature)]` and `#[cfg(feature = "something")]` will be hidden.

Rustdoc currently hides `test`, `doc` and `doctest` attributes by default and reserves the right to change the list of "hidden by default" attributes.

The attribute accepts only a list of identifiers and `values()`. So you can write:

```rust,ignore (nightly)
#[doc(auto_cfg(
    hide(unix, doctest),
    hide(feature, values("something")),
))]
#[doc(auto_cfg(hide()))]
```

But you cannot write:

```rust,ignore (nightly)
#[doc(auto_cfg(hide(not(unix))))]
```

So if we use `doc(auto_cfg(hide(unix)))`, it means it will hide all mentions of `unix` without a value:

```rust,ignore (nightly)
#[cfg(unix)] // nothing displayed
#[cfg(any(unix))] // nothing displayed
#[cfg(any(unix, windows))] // only `windows` displayed
```

However, it only impacts the `unix` cfg, not the feature:

```rust,ignore (nightly)
#[cfg(feature = "unix")] // `feature = "unix"` is displayed
```

Using this attribute will re-enable `auto_cfg` if it was disabled at this location:

```rust,ignore (nightly)
#[doc(auto_cfg = false)] // Disabling `auto_cfg`
pub fn foo() {}
```

And using `doc(auto_cfg)` will re-enable it:

```rust,ignore (nightly)
#[doc(auto_cfg = false)] // Disabling `auto_cfg`
pub mod module {
    #[doc(auto_cfg(hide(unix)))] // `auto_cfg` is re-enabled.
    pub fn foo() {}
}
```

The reason behind this is that `doc(auto_cfg = ...)` enables or disables the feature, whereas `doc(auto_cfg(...))` enables it unconditionally, making the first attribute to appear useless as it will be overidden by the next `doc(auto_cfg)` attribute.

Source: [`unstable-features`](https://doc.rust-lang.org/1.100.1/rustdoc/unstable-features.html#docauto_cfghide).
