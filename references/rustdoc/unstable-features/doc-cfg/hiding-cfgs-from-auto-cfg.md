# `#[doc(auto_cfg(hide(...)))]`: leaving conditions out of the markers

This attribute is used to prevent some `cfg` to be generated in the visual markers. It only applies to `#[doc(auto_cfg = true)]`, not to `#[doc(cfg(...))]`. So in the previous example:

```rust,ignore (nightly)
#[cfg(any(unix, feature = "futures-io"))]
pub mod futures {}
```

It currently displays both `unix` and `feature = "futures-io"` into the documentation, which is not great. To prevent the `unix` cfg to ever be displayed, you can use this attribute at the crate root level:

```rust,ignore (nightly)
#![doc(auto_cfg(hide(unix)))]
```

Or directly on a given item/module as it covers any of the item's descendants:

```rust,ignore (nightly)
#[doc(auto_cfg(hide(unix)))]
#[cfg(any(unix, feature = "futures-io"))]
pub mod futures {
    // `futures` and all its descendants won't display "unix" in their cfgs.
}
```

Then, the `unix` cfg will never be displayed into the documentation.

The syntax of `hide` is as follows: you can list as many `cfg` name as you want:

```rust,ignore (nightly)
#[doc(auto_cfg(hide(feature, target_os)))]
```

With the above example, it means that `#[cfg(feature)]` and `#[cfg(target_os)]` won't be displayed in the docs. However, `#[cfg(target_os = "linux)]` or `#[cfg(feature = "something")]` will be displayed because only the key without values was marked as hidden. if you want to hide some values, you can do:

```rust,ignore (nightly)
#[doc(auto_cfg(hide(feature, target_os, values("something", "linux"))))]
```

In this case, `#[cfg(feature = "linux")]`, `#[cfg(feature = "something")]`, `#[cfg(target_os = "something")]` and `#[cfg(target_os = "linux")]` will be hidden. All listed keys will be impacted by `values(...)`. You can split them by having two `hide`:

```rust,ignore (nightly)
#[doc(auto_cfg(
    hide(feature, values("something")),
    hide(target_os, values("linux")),
))]
```

Now, only `#[cfg(feature = "something")]` and `#[cfg(target_os = "linux")]` will be hidden. If you want to hide a key and all its values, you can use `any()`:

```rust,ignore (nightly)
#[doc(auto_cfg(
    hide(feature, values(any())),
))]
```

If you want to hide only when there is no value you can use `none()`:

```rust,ignore (nightly)
#[doc(auto_cfg(
    hide(feature, values("something", none())),
))]
```

Source: [`unstable-features`](https://doc.rust-lang.org/1.100.1/rustdoc/unstable-features.html#docauto_cfghide).
