# `std::str::pattern` module: the string pattern API

- Open when choosing what to use from `std::str::pattern`: the string Pattern API. [`std::str::pattern` module](pattern-module.md).
- Open when implementing, calling or bounding on `Searcher`, a searcher for a string pattern. [`std::str::pattern::Searcher` trait](searcher-trait.md).
- Open when implementing, calling or bounding on `ReverseSearcher`, a reverse searcher for a string pattern. [`std::str::pattern::ReverseSearcher` trait](reverse-searcher-trait.md).
- Open when implementing, calling or bounding on `DoubleEndedSearcher`, a marker trait to express that a `ReverseSearcher` can be used for a `DoubleEndedIterator` implementation. [`std::str::pattern::DoubleEndedSearcher` trait](double-ended-searcher-trait.md).
- Open when working with `Utf8Pattern`: result of calling `Pattern::as_utf8_pattern()`. [`std::str::pattern::Utf8Pattern` enum](utf8-pattern-enum.md).
- Open when working with `SearchStep`: result of calling `Searcher::next()` or `ReverseSearcher::next_back()`. [`std::str::pattern::SearchStep` enum](search-step-enum.md).
- Open when naming the searcher type behind a pattern that is one character or a set of characters. [`std::str::pattern`: `CharSearcher`, `CharArraySearcher`, `CharArrayRefSearcher` and `CharSliceSearcher`](char-and-char-array-and-slice-searchers.md).
- Open when naming the searcher type behind a pattern that is a closure or function over `char`. [`std::str::pattern::CharPredicateSearcher` struct](char-predicate-searcher-struct.md).
- Open when naming the searcher type behind a pattern that is a `&str`. [`std::str::pattern::StrSearcher` struct](str-searcher-struct.md).
- Open when checking whether a `char`, a slice of them, a string or a closure can be passed to `find` or `split`. [`std::str::pattern::Pattern` trait: which types are patterns and what they match](pattern-trait.md).
- Open when implementing the trait for an own pattern type, or calling its search and strip methods directly. [`Pattern`: `into_searcher`, `is_contained_in`, `is_prefix_of`, `is_suffix_of`, `strip_prefix_of`, `strip_suffix_of` and `as_utf8_pattern`](pattern-searching-containment-and-stripping.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
