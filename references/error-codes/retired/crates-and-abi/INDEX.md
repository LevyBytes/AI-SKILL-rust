# Retired error codes: entry points, crates and foreign functions

- Open when older compiler output shows E0136 for a binary with two functions named `main`. [Retired error code E0136: more than one `main` function](e0136.md).
- Open when older compiler output shows E0137 for two functions marked `#[main]`. [Retired error code E0137: more than one `#[main]` function](e0137.md).
- Open when older compiler output shows E0138 for two functions marked `#[start]`. [Retired error code E0138: more than one `#[start]` function](e0138.md).
- Open when older compiler output shows E0132 for type parameters on the function marked `#[start]`. [Retired error code E0132: a `#[start]` function with type parameters](e0132.md).
- Open when older compiler output shows E0647 for a `where` clause on the function marked `#[start]`. [Retired error code E0647: a `#[start]` function with a `where` clause](e0647.md).
- Open when older compiler output shows E0523 for two files that both match an `extern crate` or `--extern` name. [Retired error code E0523: several library files for one crate](e0523.md).
- Open when older compiler output shows E0457 for a plugin crate that lacks `crate-type = ["dylib"]`. [Retired error code E0457: a compiler plugin built only as rlib](e0457.md).
- Open when older compiler output shows E0498 for `#![plugin(...)]` that does not name one plugin. [Retired error code E0498: a malformed `#[plugin]` attribute](e0498.md).
- Open when older compiler output shows E0458 for `#[link(kind = "...")]` with a word other than `static`, `dylib`, `framework` or `raw-dylib`. [Retired error code E0458: an unknown `kind` in `#[link]`](e0458.md).
- Open when older compiler output shows E0724 for `#[ffi_returns_twice]` outside an `extern` block. [Retired error code E0724: `#[ffi_returns_twice]` on an ordinary function](e0724.md).
- Open when older compiler output shows E0755 for `#[ffi_pure]` outside an `extern` block. [Retired error code E0755: `#[ffi_pure]` on an ordinary function](e0755.md).
- Open when older compiler output shows E0756 for `#[ffi_const]` outside an `extern` block. [Retired error code E0756: `#[ffi_const]` on an ordinary function](e0756.md).
- Open when older compiler output shows E0775 for `#[cmse_nonsecure_entry]` on a target other than `thumbv8m`. [Retired error code E0775: `#[cmse_nonsecure_entry]` without TrustZone-M](e0775.md).
- Open when older compiler output shows E0776 for a `#[cmse_nonsecure_entry]` function that is not `extern "C"`. [Retired error code E0776: `#[cmse_nonsecure_entry]` without the C ABI](e0776.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
