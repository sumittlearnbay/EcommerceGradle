# Parser Implementation Roadmap and Recommendation

This document provides a final recommendation for the future of the AuraLang parser, based on the findings in the grammar audit, gap analysis, and technical debt report.

---

## Recommendation: (D) Generate Parser from Grammar

It is strongly recommended to **abandon the hand-written recursive descent parser** and migrate to a **parser generator** like `pest`.

This involves:
1.  Finalizing the `auralang.ebnf` grammar.
2.  Translating this grammar into the `pest` grammar format.
3.  Using `pest` to automatically generate a parser from the grammar.
4.  Writing a new, clean "AST builder" that walks the Concrete Syntax Tree (CST) produced by `pest` and creates the AuraLang Abstract Syntax Tree (AST).

---

## Tradeoff Analysis

### A. Continue Hand-written Recursive Descent Parser

-   **Pros**:
    -   No new dependencies.
    -   Team is already familiar with the existing code.
-   **Cons**:
    -   **Extremely High Maintenance Burden**: The current parser is unmaintainable. Adding new features like loops, match expressions, or proper operator precedence will involve complex manual coding that is highly prone to bugs.
    -   **Poor Error Handling**: Implementing good error recovery in a hand-written parser is notoriously difficult and time-consuming.
    -   **Proven Failure**: The current prototype has already demonstrated that this approach is too complex and error-prone to support the target language features. Continuing down this path will lead to compounding technical debt.
-   **Implementation Cost**: Very High, and likely to fail.

### B. Migrate to Pratt Parser

-   **Pros**:
    -   Excellent for parsing expressions with complex operator precedence.
    -   Generally faster than parser combinators.
-   **Cons**:
    -   More complex to implement than a simple recursive descent parser.
    -   Primarily focused on expressions; statement parsing logic would still need to be managed carefully.
    -   Still a hand-written parser, meaning the grammar is defined implicitly in the code, which can be harder to reason about than a formal grammar file.
-   **Implementation Cost**: High.

### C. Migrate to Parser Combinator Architecture (e.g., `nom`)

-   **Pros**:
    -   Parsers are built in Rust code, which can feel more integrated.
    -   Can be very fast.
-   **Cons**:
    -   The learning curve for `nom` is steep.
    -   Error reporting is a known challenge and often requires significant boilerplate.
    -   The resulting parser code can be dense and difficult to read, obscuring the underlying grammar.
-   **Implementation Cost**: High.

### D. Generate Parser from Grammar (e.g., `pest`) - **RECOMMENDED**

-   **Pros**:
    -   **Decouples Grammar from Logic**: The language grammar is defined in a clean, easy-to-read `.pest` file. This becomes the single source of truth.
    -   **Excellent Error Reporting**: `pest` has built-in features for generating human-readable error messages with context, solving one of the biggest problems with the current parser.
    -   **Greatly Reduced Maintenance**: Adding a new keyword or operator is often as simple as adding a line to the grammar file, not rewriting complex Rust functions.
    -   **Removes All Debt**: This approach forces the removal of all existing parser debt (hardcoded paths, special cases, etc.) and replaces it with a clean, structured process.
-   **Cons**:
    -   Adds a new dependency and build step (`pest_generator`).
    -   Requires learning the `pest` grammar syntax (which is very similar to EBNF).
-   **Implementation Cost**: **Medium**. While it's a rewrite, the process is straightforward: define the grammar, generate the parser, and write the AST conversion layer. This is significantly less complex and risky than trying to fix the current hand-written parser.

---

### Justification for Recommendation (D)

The current parser is not a foundation to build upon; it is a liability that must be replaced. A parser generator like `pest` provides the most robust, maintainable, and scalable path forward. It directly addresses the biggest weaknesses of the current system—poor error handling and extreme difficulty in adding new features—by formalizing the grammar and automating the complex task of parsing it. This will allow the development team to focus on what matters: implementing the rest of the compiler and language features, rather than fighting a brittle, hand-written parser.
