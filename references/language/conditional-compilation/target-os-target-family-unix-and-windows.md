# `target_os`, `target_family`, `unix` and `windows`

## `target_os`

r[cfg.target_os]

r[cfg.target_os.def]
Key-value option set once with the target's operating system. This value is similar to the second and third element of the platform's target triple.

r[cfg.target_os.values]
Example values:

* `"windows"`
* `"macos"`
* `"ios"`
* `"linux"`
* `"android"`
* `"freebsd"`
* `"dragonfly"`
* `"openbsd"`
* `"netbsd"`
* `"none"` (typical for embedded targets)

## `target_family`

r[cfg.target_family]

r[cfg.target_family.def]
Key-value option providing a more generic description of a target, such as the family of the operating systems or architectures that the target generally falls into. Any number of `target_family` key-value pairs can be set.

r[cfg.target_family.values]
Example values:

* `"unix"`
* `"windows"`
* `"wasm"`
* Both `"unix"` and `"wasm"`

## `unix` and `windows`

r[cfg.target_family.unix]

`unix` is set if `target_family = "unix"` is set.

r[cfg.target_family.windows]
`windows` is set if `target_family = "windows"` is set.

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html#target_os).
