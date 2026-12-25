# `std::fmt`: the flags `+`, `#` and `0`

## Sign/`#`/`0`

```rust
assert_eq!(format!("Hello {:+}!", 5), "Hello +5!");
assert_eq!(format!("{:#x}!", 27), "0x1b!");
assert_eq!(format!("Hello {:05}!", 5),  "Hello 00005!");
assert_eq!(format!("Hello {:05}!", -5), "Hello -0005!");
assert_eq!(format!("{:#010x}!", 27), "0x0000001b!");
```

These are all flags altering the behavior of the formatter.

* `+` - This is intended for numeric types and indicates that the sign
        should always be printed. By default only the negative sign of signed values
        is printed, and the sign of positive or unsigned values is omitted.
        This flag indicates that the correct sign (`+` or `-`) should always be printed.
* `-` - Currently not used
* `#` - This flag indicates that the "alternate" form of printing should
        be used. The alternate forms are:
    * `#?` - pretty-print the [`Debug`](../../core/fmt/debug-trait/debug-trait.md) formatting (adds linebreaks and indentation)
    * `#x` - precedes the argument with a `0x`
    * `#X` - precedes the argument with a `0x`
    * `#b` - precedes the argument with a `0b`
    * `#o` - precedes the argument with a `0o`

  See [Formatting traits](formatting-traits.md#formatting-traits) for a description of what the `?`, `x`, `X`,
  `b`, and `o` flags do.

* `0` - This is used to indicate for integer formats that the padding to `width` should
        both be done with a `0` character as well as be sign-aware. A format
        like `{:08}` would yield `00000001` for the integer `1`, while the
        same format would yield `-0000001` for the integer `-1`. Notice that
        the negative version has one fewer zero than the positive version.
        Note that padding zeros are always placed after the sign (if any)
        and before the digits. When used together with the `#` flag, a similar
        rule applies: padding zeros are inserted after the prefix but before
        the digits. The prefix is included in the total width.
        This flag overrides the [fill character and alignment flag](width-fill-and-alignment.md#fillalignment).

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
