# AuraLang v0.1 Grammar Freeze Report

This report assesses the stability of the proposed v0.1 language grammar and provides a final recommendation on the parsing technology to be used for implementation.

---

## 1. Grammar Stability Score

This score reflects the confidence in the feature's design as specified in `auralang-spec-v0.1.md`.

| Feature | Stability | Justification |
|---|---|---|
| **Core Syntax** |
| Modules & Imports | **Stable** | Standard, unambiguous syntax. |
| Variables (`let`) | **Stable** | Simple and well-understood. |
| Functions | **Stable** | Standard declaration syntax. |
| Structs & Entities | **Stable** | Common record-type syntax. |
| Operators & Precedence | **Stable** | Follows established conventions from C-family languages. |
| **Control Flow** |
| If / Else | **Stable** | Standard control flow construct. |
| While Loops | **Stable** | Standard loop construct. |
| For-In Loops | **Stable** | Common iterator loop syntax. |
| Break / Continue | **Stable** | Standard loop control statements. |
| **Advanced Types** |
| Enums | **Stable** | Syntax for simple C-style enums is well-defined. |
| Match Expressions | **Stable** | Syntax for exhaustive pattern matching is clear. |
| **Experimental Features** |
| Traits & Implementations | **Experimental** | The syntax is defined, but the semantics of dispatch (static vs. dynamic) and associated types are complex and may require refinement. |
| Generics | **Experimental** | The basic syntax is clear, but the implementation details (monomorphization vs. boxing) and interaction with traits (trait bounds) are complex and may influence the final syntax. |
| **Collections** |
| `List<T>`, `Map<K,V>`, `Set<T>` | **Stable** | The types are well-defined. The API (e.g., `.add()`, `.get()`) is a standard library concern, not a grammar concern. |

---

## 2. Final Parser Recommendation

The complexity and feature set of the frozen v0.1 grammar provide a clear basis for a final decision on parsing technology.

### Grammar Complexity Analysis

- **Operator Precedence**: The language has a multi-level operator precedence hierarchy, which is non-trivial to manage in a hand-written recursive descent parser.
- **Context-Sensitive Keywords**: The language does not have significant context-sensitive keywords, which simplifies parsing.
- **Syntactic Ambiguity**: The grammar is designed to be unambiguous (LR(1)).
- **Feature Set**: The inclusion of `match`, generics, and traits, even if experimental, introduces significant syntactic complexity that the original hand-written parser was not designed to handle.

### Recommendation: (D) Migrate to Parser Generator (`pest`)

The recommendation to **migrate to a parser generator** is strongly reaffirmed.

- **Evidence**: The v0.1 specification includes features like `match` expressions, a full operator precedence table, and the syntax for generics and traits. The `parser-gap-analysis.md` demonstrated that a hand-written parser for such a feature set is difficult to get right, leading to hacks and architectural debt. The `auralang.ebnf` file provides a nearly complete blueprint for a `pest` grammar.

- **Justification**:
    1.  **Reduced Implementation Cost**: Writing a `pest` grammar file based on the EBNF is significantly faster and less error-prone than manually implementing dozens of parsing functions, especially for complex rules like `match` arms and generic type parameters.
    2.  **Guaranteed Correctness**: `pest` will generate a parser that correctly adheres to the specified grammar, eliminating the risk of subtle bugs in a hand-written implementation.
    3.  **Future-Proofing**: The "Experimental" features (Traits, Generics) are the most complex. A `pest`-based parser makes it trivial to modify or extend their syntax during the experimental phase without rewriting large parts of the compiler. If the team decides to add a new operator or statement in v0.2, the cost is minimal.
    4.  **Superior Error Reporting**: `pest` provides excellent, out-of-the-box error reporting capabilities, which is a critical requirement for a v1.0 release and a major weakness of all hand-written approaches.

### Alternative Rejection

- **Keep Current Parser**: **Rejected**. It is demonstrably incapable of parsing the v0.1 spec.
- **Pratt + RD Hybrid**: **Rejected**. While a powerful technique, it still requires significant hand-written code and expertise to implement correctly. The benefits over `pest` for this grammar are not sufficient to justify the higher implementation and maintenance cost.
- **Chumsky / Nom (Parser Combinators)**: **Rejected**. These libraries are powerful but have a steeper learning curve and can lead to less readable parser code compared to the declarative nature of a `pest` grammar. For a language of this complexity, the clarity of a separate grammar file is a major advantage.
