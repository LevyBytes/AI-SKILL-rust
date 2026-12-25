# `target_arch`, `target_endian` and `target_pointer_width`

## `target_arch`

r[cfg.target_arch]

r[cfg.target_arch.def]
Key-value option set once with the target's CPU architecture. The value is similar to the first element of the platform's target triple, but not identical.

r[cfg.target_arch.values]
Example values:

* `"x86"`
* `"x86_64"`
* `"mips"`
* `"powerpc"`
* `"powerpc64"`
* `"arm"`
* `"aarch64"`

## `target_endian`

r[cfg.target_endian]

Key-value option set once with either a value of "little" or "big" depending on the endianness of the target's CPU.

## `target_pointer_width`

r[cfg.target_pointer_width]

r[cfg.target_pointer_width.def]
Key-value option set once with the target's pointer width in bits.

r[cfg.target_pointer_width.values]
Example values:

* `"16"`
* `"32"`
* `"64"`

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html#target_arch).
