---
name: ubiquitous-language
description: Builds and maintains the project's ubiquitous language (DDD) in docs/domain.md. Use when discussing the domain, naming a domain concept in code or prose, or changing a domain term.
---

# Ubiquitous language

`docs/domain.md` is the project's glossary: the domain's terms and what each one means, for a
single bounded context. Read it whenever this skill is in use.

## Speak the language

Use each term exactly as written, in code, prose, and conversation; where you meet a word from an
_Avoid_ list, use its term instead. For a concept with no term yet, propose one.

## Sharpen the language

While the user discusses the domain, test each domain term that is new, unclear, or used
differently from its definition:

- **Conflict**: they use a term differently from its definition. Quote the definition, say how
  their use differs, and ask which is right.
- **Overload**: one word could mean two concepts ("account": the **Customer** or the **User**?).
  Name the concepts and propose one term for each.
- **Boundary**: how two concepts relate is unclear. Pose a concrete edge case that forces the
  answer ("an **Order** ships in two parts and the **Customer** cancels after the first: what
  happens to the **Invoice**?").
- **Code**: they state how something works. Check the code that implements it; if it disagrees,
  show both and ask which is right.

A term is **resolved** when the user has agreed its name and its meaning.

## Record the language

The moment a term is resolved, write it into `docs/domain.md` and say so in one line ("Added
**Refund** to docs/domain.md."). Create the file with the first resolved term:

```md
# <Domain name>

<One or two sentences: what this domain is and who it serves.>

## Language

**Order**:
A request from a **Customer** to buy one or more **Products**.
_Avoid_: purchase, transaction
```

- **Definition**: one or two sentences saying what the thing is. Behaviour, rules about it, and
  implementation belong in code, tests, and ADRs.
- **_Avoid_**: the synonyms rejected for this term. Omit the line when there are none.
- **Links**: bold every other glossary term a definition mentions.
- **Scope**: concepts of this domain only. General software concepts (retry, cache, request,
  error) stay out, however often the project uses them.
- **Groups**: once terms form clusters, group them under `###` headings within `## Language`.

To rename a term, update its entry, add the old name to its _Avoid_ list, and update every
definition that mentions it. To remove one, delete its entry and its mentions. Then list, in
one line, where the code still uses the old word; change the code only when the user asks.
