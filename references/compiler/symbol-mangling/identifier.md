# Identifier: names, lengths and Punycode

> identifier → *[disambiguator](disambiguator.md)*<sub>opt</sub> *undisambiguated-identifier*
>
> undisambiguated-identifier → `u`<sub>opt</sub> *[decimal-number](decimal-and-base-62-numbers.md#common-rules)* `_`<sub>opt</sub> *bytes*
>
> bytes → {*UTF-8 bytes*}

An *identifier* is a named label used in a *[path](path-productions.md)* to refer to an entity.
It consists of an optional *[disambiguator](disambiguator.md)* followed by an *undisambiguated-identifier*.

The disambiguator is used to disambiguate identical identifiers that should not otherwise be considered the same.
For example, closures have no name, so the disambiguator is the only differentiating element between two different closures in the same parent path.

The undisambiguated-identifier starts with an optional `u` character,
which indicates that the identifier is encoded in [Punycode](#punycode-identifiers).
The next part is a *[decimal-number](decimal-and-base-62-numbers.md#common-rules)* which indicates the length of the *bytes*.

Following the identifier size is an optional `_` character which is used to separate the length value from the identifier itself.
The `_` is mandatory if the *bytes* starts with a decimal digit or `_` in order to keep it unambiguous where the *decimal-number* ends and the *bytes* starts.

*bytes* is the identifier itself encoded in UTF-8.

> **Recommended Demangling**
>
> The display of an *identifier* can depend on its context.
> If it is Punycode-encoded, then it may first be decoded before being displayed.
>
> The *[disambiguator](disambiguator.md)* may or may not be displayed; see recommendations for rules that use *identifier*.

## Punycode identifiers

Because some environments are restricted to ASCII alphanumerics and `_`,
Rust's [Unicode identifiers](../../language/lexical-structure/identifiers.md) may be encoded using a modified version of [Punycode](https://tools.ietf.org/html/rfc3492).

For example, the function:

```rust
mod gödel {
  mod escher {
    fn bach() {}
  }
}
```

would be mangled as:

```text
_RNvNtNtCsgOH4LzxkuMq_7mycrateu8gdel_5qa6escher4bach
                              ││└───┬──┘
                              ││    │
                              ││    └── gdel_5qa translates to gödel
                              │└─────── 8 is the length
                              └──────── `u` indicates it is a Unicode identifier
```

Standard Punycode generates strings of the form `([[:ascii:]]+-)?[[:alnum:]]+`.
This is problematic because the `-` character
(which is used to separate the ASCII part from the base-36 encoding)
is not in the supported character set for symbols.
For this reason, `-` characters in the Punycode encoding are replaced with `_`.

Here are some examples:

| Original        | Punycode        | Punycode + Encoding |
|-----------------|-----------------|---------------------|
| føø             | f-5gaa          | f_5gaa              |
| α_ω             | _-ylb7e         | __ylb7e             |
| 铁锈             | n84amf          | n84amf              |
| 🤦              | fq9h            | fq9h                |
| ρυστ            | 2xaedc          | 2xaedc              |

> Note: It is up to the compiler to decide whether or not to encode identifiers using Punycode or not.
> Some platforms may have native support for UTF-8 symbols,
> and the compiler may decide to use the UTF-8 encoding directly.
> Demanglers should be prepared to support either form.

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#identifier).
