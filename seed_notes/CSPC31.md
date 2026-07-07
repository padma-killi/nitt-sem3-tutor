# CSPC31 Principles of Programming Languages - core notes

## Language evaluation criteria (Sebesta)
Readability, writability, reliability, cost. Trade-offs: e.g. flexibility of pointers vs
reliability. Influences: computer architecture (von Neumann -> imperative), programming
methodologies (structured, OOP).

## Syntax and semantics
Lexemes and tokens. CFGs and BNF; EBNF adds optional [..], repetition {..}, alternation.
Derivations (leftmost/rightmost), parse trees. Ambiguity: a grammar is ambiguous if some
sentence has two distinct parse trees; classic examples: dangling else, expression grammars
without precedence. Encode precedence by grammar layering (expr -> term -> factor) and
associativity by left/right recursion.
Attribute grammars: synthesised vs inherited attributes; used for static semantics
(e.g. type checking). Semantics approaches: operational, denotational, axiomatic
(Hoare triples {P} S {Q}, weakest precondition; loop invariants).

## Names, bindings, scope
Binding times: language design, implementation, compile, link, load, run.
Static vs dynamic binding of type and storage. Variables: name, address, value, type,
lifetime, scope. Aliases. Static scoping (lexical, nested blocks, static chains) vs
dynamic scoping (search call stack). Referencing environments. Lifetime categories:
static, stack-dynamic, explicit heap-dynamic, implicit heap-dynamic.

## Data types
Primitive types; strings (static vs dynamic length). Arrays: subscript bindings and
categories (static, fixed stack-dynamic, stack-dynamic, heap-dynamic); row-major vs
column-major address mapping: addr(a[i][j]) = base + ((i-lb1)*ncols + (j-lb2))*size.
Associative arrays. Records vs unions; discriminated vs free unions (type safety).
Pointers: dangling pointers, lost heap objects; solutions - tombstones, locks-and-keys,
garbage collection (reference counting vs mark-and-sweep). Type checking: strong typing,
name vs structural type equivalence, coercion.

## Expressions and statements
Operator precedence/associativity, side effects, operand evaluation order,
short-circuit evaluation. Assignment as expression. Selection and iteration statements:
counter-controlled loops, logically-controlled, user-located control (break/continue),
guarded commands (Dijkstra).

## Subprograms
Parameter passing: pass-by-value, by-result, by-value-result, by-reference (aliasing
issues), by-name (thunks, Jensen's device). Overloaded and generic subprograms
(C++ templates, Java generics). Nested subprograms and static chains; blocks; closures.
Implementation: activation records (return address, dynamic link, static link, parameters,
locals); stack layout for calls; displays as alternative to static chains.

## Abstraction and OOP
ADTs: information hiding; C++ classes, Java, encapsulation constructs.
OOP: inheritance, dynamic binding of method calls, virtual method tables; single vs
multiple inheritance (diamond problem); abstract classes vs interfaces.
Exception handling: Ada/C++/Java models, checked vs unchecked exceptions; event handling.

## Functional and logic programming
Lambda calculus basics; Scheme/Haskell: first-class functions, higher-order functions
(map, filter, fold), referential transparency, lazy vs eager evaluation, currying,
pattern matching, tail recursion. LISP s-expressions; let/letrec.
Prolog: facts, rules, queries; unification; backtracking; resolution and Horn clauses;
cut operator; closed-world assumption; classic programs (append, member, family trees).
Concurrency basics: tasks, semaphores, monitors, message passing (Ada rendezvous).
