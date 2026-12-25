# `std::path` module: case sensitivity and normalization

Module `std::path`. Stable since 1.0.0.

Cross-platform path manipulation.

This module provides two types, [`PathBuf`](path-buf-struct/path-buf-struct.md) and [`Path`](path-struct/path-struct.md) (akin to [`String`](../../alloc/string/string-struct/string-struct.md)
and [`str`](../../core/primitive-types/str-type/str-type.md)), for working with paths abstractly. These types are thin wrappers
around [`OsString`](../ffi/os-str/os-string-struct/os-string-struct.md) and [`OsStr`](../ffi/os-str/os-str-struct/os-str-struct.md) respectively, meaning that they work directly
on strings according to the local platform's path syntax.

Paths can be parsed into [`Component`](component-enum.md)s by iterating over the structure
returned by the [`components`](path-struct/splitting/components-and-iter.md#components) method on [`Path`](path-struct/path-struct.md). [`Component`](component-enum.md)s roughly
correspond to the substrings between path separators (`/` or `\`). You can
reconstruct an equivalent path from components with the [`push`](path-buf-struct/push.md) method on
[`PathBuf`](path-buf-struct/path-buf-struct.md); note that the paths may differ syntactically by the
normalization described in the documentation for the [`components`](path-struct/splitting/components-and-iter.md#components) method.

## Case sensitivity

Unless otherwise indicated path methods that do not access the filesystem,
such as [`Path::starts_with`](path-struct/starts-with-and-ends-with.md#starts_with) and [`Path::ends_with`](path-struct/starts-with-and-ends-with.md#ends_with), are case sensitive no
matter the platform or filesystem. An exception to this is made for Windows
drive letters.

## Path normalization

Several methods in this module perform basic path normalization by disregarding
repeated separators, non-leading `.` components, and trailing separators. These include:

- Methods for iteration, such as [`Path::components`](path-struct/splitting/components-and-iter.md#components) and [`Path::iter`](path-struct/splitting/components-and-iter.md#iter)
- Methods for inspection, such as [`Path::has_root`](path-struct/is-absolute-is-relative-and-has-root.md#has_root)
- Comparisons using [`PartialEq`](../../core/cmp/partial-eq-trait/partial-eq-trait.md), [`PartialOrd`](../../core/cmp/partial-ord-trait/deriving-partial-ord.md), and [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md)

[`Path::join`](path-struct/building/join.md) and [`PathBuf::push`](path-buf-struct/push.md) also disregard trailing slashes.

These methods **do not** resolve `..` components or symlinks. For full normalization
including `..` resolution, use [`Path::canonicalize`](path-struct/canonicalize-absolute-and-normalize.md#canonicalize) (which does access the filesystem).

## Simple usage

Path manipulation includes both parsing components from slices and building
new owned paths.

To parse a path, you can create a [`Path`](path-struct/path-struct.md) slice from a [`str`](../../core/primitive-types/str-type/str-type.md)
slice and start asking questions:

```rust
use std::path::Path;
use std::ffi::OsStr;

let path = Path::new("/tmp/foo/bar.txt");

let parent = path.parent();
assert_eq!(parent, Some(Path::new("/tmp/foo")));

let file_stem = path.file_stem();
assert_eq!(file_stem, Some(OsStr::new("bar")));

let extension = path.extension();
assert_eq!(extension, Some(OsStr::new("txt")));
```

To build or modify paths, use [`PathBuf`](path-buf-struct/path-buf-struct.md):

```rust
use std::path::PathBuf;

// This way works...
let mut path = PathBuf::from("c:\\");

path.push("windows");
path.push("system32");

path.set_extension("dll");

// ... but push is best used if you don't know everything up
// front. If you do, this way is better:
let path: PathBuf = ["c:\\", "windows", "system32.dll"].iter().collect();
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs).
