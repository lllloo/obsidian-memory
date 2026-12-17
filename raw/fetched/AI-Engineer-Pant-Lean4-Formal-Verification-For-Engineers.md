---
title: Your Code Has Bugs. Lean4 Has Proofs: Formal Verification for Engineers — Varun Pant
description: AI Engineer 官方閱讀版，AWS 講者從工程師視角介紹以 Lean 4 做形式化驗證的實務邊界，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/lRa9sPaMyy4-youtube-a4fdf8b98776965fc286
published: 2026-08-28
tags:
  - coding-agent
  - testing
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=youtube-a4fdf8b98776965fc286&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `lRa9sPaMyy4`（`https://www.youtube.com/watch?v=lRa9sPaMyy4`，長約 10:06，2026-08-28 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/lRa9sPaMyy4/hqdefault.jpg)

## Slide chapters

21 slide and demo groups · Timestamps are approximate.

![Slide lists limitations of LLM judging, tests, and human review for proving code correct for all inputs.](https://assets.ai.engineer/sites/aiecode2025/sha256/82ad3171c18681d56195281234b079e6d946c7b65f23e613bd9ff3361cf55c21.webp)

The problem 0:12 LLM judging is probabilistic, tests cover only some inputs, and human review struggles to match agent speed. None establishes correctness for all inputs.

![Slide contrasts code review methods with formal verification for proving correctness.](https://assets.ai.engineer/sites/aiecode2025/sha256/2837b382e0e13396d67b59b204ef4108e62bf8fabfa497c855252bab97b089c7.webp)

The problem 0:36 As coding agents produce more code, LLM judgments are probabilistic, tests cover selected inputs, and human review struggles to keep pace. Formal verification can prove code meets a specification for all inputs.

![Slide explains that a tool proves code satisfies a specification, alongside logos of verification tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e9fb96e1b83da748b0d823facec76b7fd9d727b1e8cdfc2cd935c0a4fc5895c.webp)

Formal verification 0:49 A developer defines correctness in a specification; a verification tool then proves that the code satisfies it for every possible input.

![Slide lists four steps from writing and validating a specification to proving an implementation matches it.](https://assets.ai.engineer/sites/aiecode2025/sha256/98a7ee9c1c5fa57fe9c9816bcafdb85fe2b0e828488ecac0165d7eab5bf054bc.webp)

How do you use formal verification? 2:02 Humans write and validate a specification. An AI coding agent implements it, and a verification tool proves the implementation matches the spec.

![Slide describes Lean as a programming language and proof assistant with a small trusted kernel.](https://assets.ai.engineer/sites/aiecode2025/sha256/ef4785984d1bd527363ed2c4d48d9cdac5d476961dc851b1ae34ff62a492c885.webp)

What is Lean? 2:12 Lean uses one language for definitions and proofs, with no translation layer. It is implemented in Lean and has a small trusted kernel; proofs can be exported for independent checking.

![Lean code reverses a list and proves a property of reversing appended lists.](https://assets.ai.engineer/sites/aiecode2025/sha256/88107f3a0adc1fe5a998ec4776347105e1fc5cb4c79f7d78bd15fa6b769cd6ed.webp)

Code and proof in the same language 2:31 A Lean file defines list reversal and proves that reversing appended lists yields the reverse of each list in opposite order. Tactics do the proof work; the kernel checks it.

![A chessboard accompanies a diagram of an LLM trying tactics, proving a goal, and having the kernel confirm it.](https://assets.ai.engineer/sites/aiecode2025/sha256/2199b0bcbb972ce761c7756bd7e42091802a56eed7e38ec2deb9a10139b86cbf.webp)

Lean proof assistant 3:27 Like chess moves, tactics explore branches toward a goal. In the diagram, an LLM tries three tactics; omega proves the goal, and the kernel checks the result.

![A false list-reversal claim produces an unsolved goal, alongside notes about the kernel and a checker comparison.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8393e4416126e83cc76bc46f7f75ba32073b7503d81cb026125392356a79d02.webp)

The kernel catches mistakes 4:01 A false claim that reversing \[1, 2, 3\] leaves it unchanged produces an unsolved goal. Lean’s small kernel checks proofs; the slide also lists independent kernels in C++, Rust and Lean.

![Section title: Example 1: Spec and code in Lean.](https://assets.ai.engineer/sites/aiecode2025/sha256/b138de7b32ea76a55bc6ef2f1876917279fb512bf179486812ad57d854079a1a.webp)

Example 1: Spec and code in Lean 4:28 The first example puts both the specification and the code in Lean.

![A repository screenshot accompanies the claim that AI converted the zlib C compression library to Lean.](https://assets.ai.engineer/sites/aiecode2025/sha256/13208fa03c0790da4b118e6706faaa4ad704e63274bf0e477d1ec815f33a3a57.webp)

AI converted zlib to Lean 4:39 Pant presents the open-source lean-zip repository as an AI conversion of the C compression library zlib to Lean. He says the conversion took about a week.

![A natural-language compression round-trip specification alongside its AI-generated Lean formal specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0498a1d2328530dc1e577fb5168f095da3718d0fb5520a59460acea11f479be.webp)

AI generated specifications 4:51 AI translates the compression round-trip requirement into a Lean equality with an output-size bound. The theorem ends in sorry, a proof placeholder; Pant stresses checking the specification.

![Lean proof code and a successful build result, presented as verification by the Lean kernel.](https://assets.ai.engineer/sites/aiecode2025/sha256/7ef853bce9ec6f16edceda1ddde03a4f59183541aa28be992fcc12da0ca2b58d.webp)

AI generated proofs 5:18 AI generated helper lemmas to prove the compression round-trip theorem. The slide shows a successful Lean build and identifies the proof as verified by the Lean kernel.

![Summary of AI-generated lemmas, tactics and theorem assembly, followed by kernel checking.](https://assets.ai.engineer/sites/aiecode2025/sha256/9547d964df453cda4d2772c1cc3f3ee225ebe1b5be0fe50cbde84eef9b2805a3.webp)

What you just saw 5:32 AI broke the problem into lemma subgoals, proved them with tactics, and assembled a theorem that the kernel checked. The example spans 1,100 theorems and ~32k lines of proof.

![Section title introducing Rust code with a functional specification in Lean.](https://assets.ai.engineer/sites/aiecode2025/sha256/c39822a9d67107f67f0ebf4d43cbec9e8932686bea11ae7e12367fbc5cb9771b.webp)

Example 2: Code in Rust, functional specification in Lean 5:56 Rust code can be paired with a functional specification or model written in Lean. Cedar is the example.

![Cedar authorization properties and verified components, with a screenshot of the Cedar website.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd77f2cf9ed2a73c5e96f802616d8776f991d28ed6ca200fdbb52a2169e4c7e2.webp)

Cedar: proved properties - verified authorization 6:05 Cedar’s Lean specification describes authorization properties: a satisfied forbid policy denies a request, while permission requires a satisfied permit policy. Its production code runs in Rust.

![Section title introducing verification of Rust code with Lean or solvers.](https://assets.ai.engineer/sites/aiecode2025/sha256/76718d9d60730a7cd2038a2d59e7ef61b1bf3d2473a1dd7f67833b195bf71caf.webp)

Example 3: Code in Rust, verify with Lean/solvers 6:34 The next example asks how to deductively verify Rust code using Lean or solvers.

![Verus code example highlights preconditions and postconditions, which are statically checked and erased at runtime.](https://assets.ai.engineer/sites/aiecode2025/sha256/6695ff44674e2456c8afafc7fde1fc54666f9a9136360c4d1c334bcd989942f6.webp)

Verifying Rust: Verus and Z3 8:01 The example requires an index to be within the vector and ensures the updated element equals t. Verus checks these conditions statically and erases them at runtime.

![Pipeline from Rust through Charon and Aeneas to Lean and proof.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1f4af053a5bf64477c5b3865783d4952e9b5fa1e8cfc7fe1f06cd70de6bdfb9.webp)

Verifying Rust: Aeneas and Lean 8:07 Aeneas translates Rust’s mid-level intermediate representation into Lean, where the resulting program can be proved with a theorem prover.

![Work-in-progress Strata diagram connects language frontends through dialects and core to solvers, model checkers, and Lean proofs.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba6b5c898e8d72da84937705def31c43fb176d23d135b72a744f8aceb739f77a.webp)

Verifying programming languages with Strata 8:23 Strata is a work in progress that lowers language dialects to a common Core, then routes programs to SMT solvers, model checkers or Lean proofs.

![Lean browser link and three steps: choose critical code, specify correctness, and have a coding agent implement and prove it.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec87996a5e7aafb00dca422514a8fa6111531cff96dbaaa7061780a8c2128fc4.webp)

Get started 9:15 Open Lean in your browser, pick critical code, and specify what correctness means. Then have a coding agent implement it and a formal verification tool prove it.

![AI Engineer World's Fair title card with the event website on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/cf82ce6e892fdc0931f263be65493a253e1d48297d8e21d6adb7d7d6abb42085.webp)

AI Engineer World's Fair 9:54 After Varun Pant thanks the audience, the closing card shows the AI Engineer World’s Fair logo above the event website.

At a glance

### Ideas worth remembering

- A proof establishes that code satisfies its specification. Validate what the specification means before generating implementation and proof.
- Tactics construct proofs through search and backtracking; a small independent kernel checks the completed argument.
- Differential testing establishes agreement only for the inputs tested. Cedar reportedly runs about 100 million random tests nightly to compare its Rust implementation and Lean specification on the same inputs.
- Start with critical code and a concrete property you can explain, then let the agent implement it and the verification tool prove it.

01 [0:12 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=12s)

### Define correctness before asking a machine to prove it

Coding agents can produce hundreds or thousands of pull requests a week. Checking that output creates a different bottleneck: an LLM judge gives a probabilistic assessment, tests exercise selected inputs, and human review struggles to keep pace. Varun Pant, who builds AI products and leads formal-verification teams at AWS, introduces formal verification as a way to prove that an implementation satisfies a specified property across every input covered by that property. [0:12](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=12s)

The first engineering task is to write what “correct” means. In the spec-driven workflow Pant introduces with Kiro, a human can write a formal specification directly in **Lean** or write natural-language requirements that an AI formalizes. The specification then needs validation: someone reviews it, or tests whether it describes the expected behavior on concrete inputs. A proof establishes agreement with the specification; a mistaken specification can therefore produce a proved implementation of the wrong requirement.

That order matters because the specification sits upstream of both implementation and verification. It remains a “living, breathing artifact” that the builder works with as requirements develop. Once its meaning is settled, the coding agent implements it and the verification tool proves the implementation matches it. Pant’s division of labor is compact: “humans own the specification, and machines own the code and proof.”

02 [2:11 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=131s)

### One language holds the function and its theorem

Lean is both a programming language and a proof assistant. Definitions and proofs use the same language, so a Lean implementation does not need a separate translation into a proof language. Pant also emphasizes extensibility—Lean is implemented in Lean—and a small trusted kernel that checks proofs. Proofs can be exported for independent checking.

List reversal supplies the first concrete example. Reversing `[1, 2, 3]` produces `[3, 2, 1]`. The accompanying theorem describes how reversal interacts with concatenation: reversing `A` followed by `B` gives the reverse of `B` followed by the reverse of `A`. Here, the talk’s “plus” means joining lists, rather than adding their elements.

To see the change, split that same list into `A = [1, 2]` and `B = [3]`. Concatenation places the `A` block before the `B` block. Reversing the combined list moves the `B` block to the front and reverses the order inside `A`, yielding `[3, 2, 1]`. Reversing the blocks separately and joining them in the opposite order produces the same result: `[3] ++ [2, 1]`. This instance makes the property visible; the theorem expresses it for every pair of lists, rather than only these three elements.

Tactics construct the proof, and the kernel checks it. This separation provides a way to accept machine-generated proofs: the machine searches for an argument, while a much smaller component checks whether that argument establishes the theorem.

[2:11](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=131s) [2:33](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=153s)

03 [3:16 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=196s)

### Search like chess, then check the result independently

Pant’s analogy is chess. The theorem is the goal, like checkmate; tactics are the moves used to reach it. Proof construction is interactive and branches into a search tree. A tactic may advance the proof, but a branch can also leave a goal unresolved. The prover then backtracks and tries another route. A plausible sequence of moves alone does not finish the job: the resulting proof must pass the kernel.

The kernel rejects an incorrect proof in Pant’s example. Confidence in the generator therefore does not substitute for checking its output. Pant describes open-source kernel implementations in C++, Rust, and Lean, and the possibility of writing an independent checker yourself. The trusted component remains the checker, even when proof search becomes large or complicated. [4:03](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=243s)

04 [4:30 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=270s)

### A compression round trip becomes 32,000 lines of proof

The next example puts both specification and implementation in Lean. Pant describes an open-source project in which AI converted zlib, the C compression library, to Lean over about a week. Its natural-language requirement is easy to understand: decompressing compressed data should return the original data. Written as an intended property, the round trip is `decompress(compress(data)) = data`. The [Lean theorem in Leo de Moura’s separate May 6, 2026 NFM presentation](https://leodemoura.github.io/static/nfm2026/) proves that round trip across compression levels for inputs satisfying `data.size < 1024 * 1024 * 1024`: strictly below 1 GiB. The proved claim therefore includes an input-size precondition that the plain-language requirement leaves unstated. [4:41](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=281s)

The AI first turns that requirement into a formal specification. After the specification is checked, it writes the Lean code and breaks the proof into helper lemmas—smaller claims that serve as subgoals. Tactics prove those claims, the claims assemble into the final theorem, and the independent kernel checks the result. Pant reports 32,000 lines of proof for this example. That quantity describes the proof artifact, rather than a count of test cases.

How does one readable requirement lead to such a large proof? The flow below separates the initial decision about meaning from the generated implementation and proof. Specification validation comes first. The AI then expands the problem into code and lemmas, and the kernel checks the assembled argument. The checker’s position at the end explains why validating the requirement cannot be delegated to proof checking.

### From round-trip requirement to checked theorem

<svg width="230" height="967" aria-hidden="true"><defs><marker id="_R_rq759lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 115 119 L 115 150 L 115 181" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq759lb6_)"></path><text x="115" y="154" text-anchor="middle"><tspan x="115" dy="0">Formalize</tspan></text></g> <g><path d="M 115 311 L 115 350 L 115 389" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq759lb6_)"></path><text x="115" y="346" text-anchor="middle"><tspan x="115" dy="0">Implement after</tspan> <tspan x="115" dy="16">validation</tspan></text></g> <g><path d="M 115 481 L 115 520 L 115 559" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq759lb6_)"></path><text x="115" y="516" text-anchor="middle"><tspan x="115" dy="0">Generate proof</tspan> <tspan x="115" dy="16">subgoals</tspan></text></g> <g><path d="M 115 670 L 115 701 L 115 732" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq759lb6_)"></path><text x="115" y="705" text-anchor="middle"><tspan x="115" dy="0">Assemble</tspan></text></g> <g><path d="M 115 824 L 115 855 L 115 886" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq759lb6_)"></path><text x="115" y="859" text-anchor="middle"><tspan x="115" dy="0">Check</tspan></text></g></svg>

**Round-trip requirement** Decompressing compressed data returns the original data.

**Formal specification** AI formalizes the requirement; a human reviews it or tests its meaning on inputs.

**Lean implementation** AI writes code after specification validation.

**Helper lemmas** AI decomposes the proof into subgoals and proves them with tactics.

**Final theorem** The proved lemmas assemble into the complete argument.

**Independent kernel** Checks the completed proof.

Validation precedes implementation. Helper lemmas divide the proof into manageable claims; the kernel checks their assembled result. The theorem in Leo de Moura’s separate NFM presentation, rather than one shown in Pant’s recording, covers inputs strictly below 1 GiB across compression levels.

Read the diagram as text
- **Round-trip requirement.** Decompressing compressed data returns the original data.
- **Formal specification.** AI formalizes the requirement; a human reviews it or tests its meaning on inputs.
- **Lean implementation.** AI writes code after specification validation.
- **Helper lemmas.** AI decomposes the proof into subgoals and proves them with tactics.
- **Final theorem.** The proved lemmas assemble into the complete argument.
- **Independent kernel.** Checks the completed proof.
- Round-trip requirement → Formal specification: Formalize.
- Formal specification → Lean implementation: Implement after validation.
- Lean implementation → Helper lemmas: Generate proof subgoals.
- Helper lemmas → Final theorem: Assemble.
- Final theorem → Independent kernel: Check.

05 [5:58 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=358s)

### Cedar connects Lean semantics to production Rust

Production code can stay in Rust while Lean supplies its functional specification. Cedar, an open-source authorization policy language, illustrates this arrangement: its specification is written in Lean and its production implementation runs in Rust. The critical example is “forbid trumps permit.” Whenever a forbid policy is satisfied, the request must be denied, even when permission would otherwise be available. [5:58](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=358s)

The connection between the two implementations uses differential random testing. Each generated input goes to both the Rust production code and the Lean model, and their outputs are compared. Pant reports about 100 million such tests nightly and says no version ships until the agreement requirement is satisfied. This checks the Rust implementation against the formal model on sampled inputs; it does not establish a deductive proof that the Rust code agrees with the model for every input.

The practical choice is to keep a shipping implementation in Rust and use a Lean model as the reference for its behavior. For the forbid example, agreement means both paths return denial for the same request and policies. A difference exposes a disagreement that must be resolved before release. The model gives testing a precise expected result, rather than requiring each test author to invent one.

06 [6:59 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=419s)

### Two routes from Rust to deductive verification

Deductive verification offers another way to work with Rust. Before introducing the tools, Pant distinguishes a solver from Lean’s interactive proof search. Lean resembles a chessboard on which tactics advance a goal. A solver resembles a powerful calculator: it receives a formula and answers whether that formula is satisfiable or unsatisfiable—whether its constraints can hold together. [6:59](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=419s)

- **Verus: specifications alongside code.** Verus uses Z3 to verify Rust code with annotations expressing preconditions and postconditions. A precondition states what must hold before the operation; a postcondition states what must hold afterward. These specifications are checked statically by the verifier and erased at runtime, so they do not become runtime assertions.
- **Aeneas: translate Rust into Lean.** Aeneas starts from Rust’s mid-level intermediate representation and translates it into a functional form in Lean. The translated program can then use the theorem-proving approach introduced earlier: goals, tactics, and checked proofs.

These paths place the specification in different working environments. Verus keeps it close to the Rust code and uses a solver; Aeneas brings a functional translation into Lean for theorem proving. Both differ from Cedar’s differential-testing arrangement, where the production program and model are run on matching inputs and their outputs compared.

07 [8:26 ↗](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=506s)

### Lower different languages into a shared verification core

The final technical proposal extends the compiler idea beyond Rust. Pant describes [Strata](https://raw.githubusercontent.com/strata-org/Strata/main/README.md), an open-source AWS tool. A language-specific dialect represents a program at a high level, then lowers it into Strata Core, a common low-level representation written in Lean. The intended architecture lets that representation feed different verification engines: Lean proofs, SMT solvers, or model checkers. The [architecture documentation](https://raw.githubusercontent.com/strata-org/Strata/main/docs/Architecture.md) describes the implemented analysis as a verification-condition generator with an SMT interface; broader Lean reasoning and other engine integrations remain architectural goals. Support for arbitrary languages is likewise the intention of this work in progress, rather than a claim that every language is already supported. [8:26](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=506s)

What does a shared core buy? The diagram shows where language-specific work ends and analysis begins, distinguishing the implemented SMT route from proposed engine choices. Each language needs a dialect and lowering path, but the resulting program reaches the same core. That common representation allows an analysis to be reused across languages, with additional engines intended to extend the choice of verification method.

The closing recommendation starts smaller than that infrastructure: pick your most critical code and write what correct means. Pant points to using Lean in a browser, then having a coding agent implement the specification and a verification tool prove the result. A useful first target is a property whose meaning you can inspect and care about—a compression round trip or a denial rule—before asking a machine to expand it into a proof. That is the route toward the ending’s ambition of software that is “provably correct.” [9:17](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=557s)

### A shared core supports reusable analysis

<svg width="690" height="567" aria-hidden="true"><defs><marker id="_R_rq7t9lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 345 139 L 345 170 L 345 201" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq7t9lb6_)"></path><text x="345" y="174" text-anchor="middle"><tspan x="345" dy="0">Lower</tspan></text></g> <g><path d="M 450 327.3152173913044 L 575 389 L 575 428.5" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq7t9lb6_)"></path><text x="575" y="393" text-anchor="middle"><tspan x="575" dy="0">Architectural goal</tspan></text></g> <g><path d="M 345 350 L 345 389 L 345 428" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq7t9lb6_)"></path><text x="345" y="385" text-anchor="middle"><tspan x="345" dy="0">Generate conditions</tspan> <tspan x="345" dy="16">and encode for SMT</tspan></text></g> <g><path d="M 240 327.3152173913044 L 115 389 L 115 438" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rq7t9lb6_)"></path><text x="115" y="393" text-anchor="middle"><tspan x="115" dy="0">Architectural goal</tspan></text></g></svg>

**Language-specific dialect** Represents a source program in a high-level intermediate form.

**Strata Core** Common low-level program representation written in Lean; implemented analysis generates verification conditions.

**Lean reasoning — goal** planned-engines — Broader theorem-proving support is a long-term architectural goal.

**SMT interface — implemented** implemented-engine — Verification conditions are encoded for SMT solvers.

**Model checkers — goal** planned-engines — An intended external-engine integration.

Language-specific translation precedes Strata Core. The documented implementation generates verification conditions and interfaces with SMT solvers; broader Lean reasoning and model-checker routes are architectural goals.

Read the diagram as text
- **Language-specific dialect.** Represents a source program in a high-level intermediate form.
- **Strata Core.** Common low-level program representation written in Lean; implemented analysis generates verification conditions.
- **Lean reasoning — goal.** planned-engines — Broader theorem-proving support is a long-term architectural goal.
- **SMT interface — implemented.** implemented-engine — Verification conditions are encoded for SMT solvers.
- **Model checkers — goal.** planned-engines — An intended external-engine integration.
- Language-specific dialect → Strata Core: Lower.
- Strata Core → Lean reasoning — goal: Architectural goal.
- Strata Core → SMT interface — implemented: Generate conditions and encode for SMT.
- Strata Core → Model checkers — goal: Architectural goal.

[Transcript download](https://ai.engineer/api/data/transcript?slug=youtube-a4fdf8b98776965fc286&format=json)

Full transcript

Loading transcript…

---

## 官方機器逐字稿

[0:01](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=1s) [music] >> Coding agents are generating more code than ever. Builders are generating hundreds and thousands of PRs every week. How do you know that this is correct? Using LM as a judge for the code? Well,

[0:26](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=26s) that's probabilistic. Tests? They only check some inputs, not all. Human code review doesn't scale to match agent speed. None of these can say for all inputs the code is correct. Formal verification can. Hi, I'm Varun Pant. I build AI products at AWS leading teams at in formal verification.

[0:51](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=51s) Formal verification provides mathematical proof that code is correct. For all inputs. You write what correct means, which is the specification, and a formal verification tool proves that your code satisfies it. If the proof passes, it holds for every possible input. How do you use this? Well, one way is back driven

[1:15](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=75s) development, for example, with Kiro. You write what the specification is, which is what correct means. Either you write it formally, for example, directly in Lean, or you write it in natural language, and you let the AI auto formalize it. Now, this is really important. You then validate the specification. So, either the human reviews it, or you test that it holds on some inputs. And this is

[1:41](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=101s) important because the specification is upstream. It's a living, breathing artifact that the builder interacts with. You want this to be correct. Everything else is downstream from this. The AI coding agent then goes and implements from the specification. And the formal verification tool proves that the implementation matches the specification. So, humans own the specification and

[2:06](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=126s) machines own the code and proof. Lean is a programming language and a proof assistant. It is the same language for the definitions and proofs. There's no translation layer. It is implemented in Lean, which means it's very extensible. And this is important. It has a small trusted kernel. Proofs can be exported and independently checked.

[2:33](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=153s) So, here's an example of a Lean file which has both the code and proof in the same language. At the top, you'll see the code, which is a function that reverses a list in Lean. So, reverse of one, two, and three gives three, two, and one. And right in the middle, you'll see a theorem. This is the proof. And this theorem prover approves a property which says that reverse of A plus B is in fact reverse of B plus

[2:59](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=179s) reverse of A. And this holds for every possible input. How do you do this? You have something called as tactics which do the work, which we'll get to in a second. And the kernel, remember the small trusted kernel? That checks the work. A good analogy to understand the Lean proof assistant is that of chess. So, in chess, your goal is to checkmate the opponent. And you make a bunch of moves.

[3:24](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=204s) You move the knight, you move the bishop. Similarly, in Lean, you have a bunch of tactics which are your moves. And it's the same chess board. It's interactive. You want to prove the goal, the theorem, checkmate. And you're kind of going down a tree. So, you're traversing the tree, you're trying different tactics. Maybe for some goals, you're not able to prove it, so you backtrack and then you try

[3:49](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=229s) another a branch of the tree. Very similar to chess. And finally, you get a goal that hopefully proves the theorem, and then that small independent kernel confirms and checks it. The kernel catches the mistake. So, here's an example at the top where an incor- incorrect proof is rejected immediately. And you only need to trust the small kernel.

[4:14](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=254s) The good thing is that you can have multiple independent kernels. You yourself can actually go write one. It's completely open source. You have kernels in C++, Rust, Lean. That's uh a link to the Arena Lang where you can go and add a kernel. So, let's look at some examples where you can put this to practice. The first one is having the specification and code both being in Lean.

[4:41](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=281s) Now, this is open source Andreo. AI converted zlib, which is a C compression library, to Lean. Now, granted this happened over a week or so. But, kind of going back to our specification methodology that we mentioned where you had specification at the top and then verification for the code, we'll kind of see the same thing here. So, the natural language specification says that you decompress

[5:06](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=306s) the output of compress returning the original data. And then, you have an AI that generates the formal spec. Now, remember this is important. Checking the specification is key. After you do that, the AI goes and writes your code in Lean, and then generates these helper lemma subgoals, and proves the theorem. And at the bottom, you can see that it's verified with that small independent

[5:32](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=332s) kernel. So, what you just saw was that AI decomposed the problem into lemmas, which are subgoals. It proved each of them using tactics. Remember the chess moves that we were making? And it assembled it into a final theorem. Checkmate. And the kernel checked it. And this particular example had 32,000 lines of proof. So, it was

[5:55](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=355s) pretty big. Let's take another example. What if you have code in Rust? Well, you can write the functional specification of it or the model in Lean. An example of that is Cedar. Cedar is an open-source authorization policy language, which is used by AWS verified permissions and access. The specification of Cedar is written in Lean. The production code runs in Rust.

[6:22](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=382s) Why is this important? Because let's take an example. You have forbid Trump's permit. You want to make sure that for any forbid policy being satisfied, the request is always denied. This is key. Here you can see the example of what I was talking about, which is you have the Rust production code and you have the functional specification in Lean, and you run differential random testing to check that both of those for the same

[6:47](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=407s) inputs give the same output. And there's about 100 million differential random tests uh run nightly. No version ships until this is satisfied. Let's take another example. What if you have code in Rust and you want to deductively verify with Lean or solvers? Before we go there, let's quickly talk about this new term solvers. So, remember we spoke of Lean being this

[7:13](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=433s) chessboard interactive where you're making a bunch of moves trying to checkmate. A solver is a calculator, a very powerful one. You feed in a formula and it returns an output. In this case, satisfiable or unsatisfiable. So, an example of this is Verus, also an open-source tool. It uses this solver, this very powerful

[7:37](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=457s) calculator, Z3. And if folks are familiar with adding annotations, it's kind of similar to that where you can add specifications in the form of that. And the code is in line. So, you see these two requires and ensure keywords, that's what we call a pre and post condition. What must be true before and what must be true after. And this is a static check. It's

[8:02](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=482s) enforced by the verifier and erased at runtime. So, almost like ghost code. Another example of this is Eneus, which uses the mid-level intermediate representation for Rust and does a functional translation to Lean. And right after that, you use the same theorem prover, the same chessboard that we spoke of. Now, you may be asking, well, what if I

[8:28](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=508s) have any programming language? We at AWS have been working on an open-source tool called Strata. This is work in progress, but the idea is that you can have any programming language and you yourself can create what we call a dialect. Think of this like a compiler. You have a high-level intermediate representation and you lower it down to a low-level intermediate representation, which is

[8:53](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=533s) what Strata core is. Now, this is written in Lean. After you have all of these programs talking in the same language, which is the Strata core, you can dispatch it to any of the engines. For example, the Lean proof, remember the chessboard, or the very powerful calculator, SMT solvers, or model checkers. So, you can get started with this today.

[9:19](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=559s) You can go to Lean in in your browser with the link I pasted, and you can pick your most critical code, write what correct means, which is the specification, which is very important, and then you can let your coding agent implement it and your formal verification tool prove it. So, hopefully in this brave new world, we have software and systems that are not probably correct, but probably

[9:45](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=585s) correct. Thank you. >> [music]
