# alloc: Vec, String, Box, Rc, Arc and ordered collections

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents 709 reference pages. It covers `Vec`, `String`, `Box`, `Rc`, `Arc`, `Cow`, `BTreeMap`, `VecDeque`, `BinaryHeap`, `LinkedList` and allocation. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Starting point | Used when |
| --- | --- |
| [`std::collections` part of `alloc`: `VecDeque`, `BTreeMap`, `BTreeSet`, `BinaryHeap` and `LinkedList`](collections/INDEX.md) | Storing data in a queue, a sorted map or set, a priority queue or a linked list, or handling a `TryReserveError`. 243 pages. |
| [`std::vec` module](vec/INDEX.md) | Using `std::vec`, including `Vec`, `ExtractIf`, `Splice` and `PeekMut`: a contiguous growable array type with heap-allocated contents, written `Vec<T>`. 78 pages. |
| [`std::sync` part of `alloc`: `Arc`, `Weak` and `UniqueArc`](sync/INDEX.md) | A value needs several owners across threads, or a reference that does not keep it alive. 70 pages. |
| [`std::rc` module: `Rc`, `Weak` and `UniqueRc`](rc/INDEX.md) | A value needs several owners within one thread, or a reference that does not keep it alive. 68 pages. |
| [`std::string` module](string/INDEX.md) | Using `std::string`, including `String`, `ToString`, `Drain` and `FromUtf16Error`: a UTF-8–encoded, growable string. 57 pages. |
| [`std::io` part of `alloc`: `Read`, `BufRead` and buffered readers and writers](io/INDEX.md) | Reading from any source, buffering input or output, going over lines, or creating and unwrapping an `io::Error`. 56 pages. |
| [`std::boxed` module: `Box` and `ThinBox`](boxed/INDEX.md) | A value is owned through a pointer to the heap, or the layout and aliasing rules of `Box` matter. 51 pages. |
| [`alloc::ffi::c_str` module](ffi-c-str/INDEX.md) | Using `alloc::ffi::c_str`, including `CString`, `IntoStringError`, `NulError` and `FromVecWithNulError`: `CString` and its related types. 20 pages. |
| [`std::borrow::Cow` enum, with its methods and its trait implementations](cow-enum/INDEX.md) | Working with `Cow`, a clone-on-write smart pointer. 12 pages. |
| [`std::fmt` module: format strings](fmt/INDEX.md) | Writing or reading the `{}` syntax of `format!`, `println!` and `write!`: arguments, width, precision, flags and traits. 12 pages. |
| [`std::slice` part of `alloc`: slice methods that allocate](slice/INDEX.md) | A slice is sorted stably, copied into a vector, repeated, joined or concatenated. 12 pages. |
| [`std::str` part of `alloc`: `str` methods that allocate](str/INDEX.md) | A new string is made from a string slice: other case, replaced text or repetition. 9 pages. |

## When agents load this subskill

Open when using `Vec`, `String`, `Box`, `Rc`, `Arc`, `Cow`, `BTreeMap`, `VecDeque` or `format!`.

## The work behind the references

The pages copy the official text and code of Rust 1.100.1, one subject to a file.

[Source provenance](../source-provenance.md) lists the upstream files and every kind of change.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/alloc/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
