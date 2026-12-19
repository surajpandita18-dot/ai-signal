# AI can now prove its code is correct. It still can't prove you asked for the right thing.

*By Suraj Pandita, AI product manager · 19 Dec 2026*

On 17 December, Anthropic quietly put a new programming language on GitHub. It's called **Rattle**, and the pitch is simple enough to fit in a tweet: if AI is going to write most of our code, it should also hand us a **mathematical proof** that the code does what we asked.

The internet did what it does. "Anthropic released its own programming language!" posts went viral within a day. Most of them got the headline right and the story wrong.

I went through the actual repository (README, threat model, build docs) so you don't have to. Here's what Rattle really is, what the viral version missed, and why it matters if you build products.

---

## First, what Rattle actually does

Today we check code with **tests**. A test says: "for these 50 inputs, the program behaved." It says nothing about input number 51.

**Formal verification** is different. You write a rule, say "this function never reads past the end of the list", and a proof checker confirms the rule holds for **every possible input**. Not most. Every.

Rattle is a Rust-like language built for exactly that. Every function carries a contract (`requires` / `ensures`), the contracts are written in Anthropic's own proof language, **AnTT**, and the compiler has to prove that what it produces still obeys them, all the way down to the bytes your processor runs.

Anthropic's reason, in its own words: *"formal verification of programs is a critical technology for enabling the correct and secure development of software when LLMs write most code."*

Translation: humans can't review a million lines a day. A proof checker can.

## The demos are wilder than the headline

The viral posts mentioned Doom. They skipped the parts that made me stop scrolling:

- **A verified zlib that's faster than the best unverified one.** It decompresses files about **1.5x as fast as libdeflate** in Anthropic's preliminary benchmark, and even its hand-written AVX-512 assembly is proved correct. "Safe" and "fast" usually trade off. Here they didn't.
- **A ray tracer proved from physics to pixels.** The spec is proven to converge to the rendering equation, and the proof runs down through floating point, SIMD and threads.
- **Nearly all of Lean's Mathlib**, over **230,000 theorems**, translated and re-checked in AnTT.
- **The AI-assisted Riemann Hypothesis proof** (Levent Alpöge with Claude) translated into **1.4 GB** of AnTT proof terms and checked. Anthropic notes it is *not yet peer-reviewed*.
- **A whole computer, in maths.** Their formal model of an x86 processor boots Linux on four cores, runs GCC, Python, Java, nginx and yes, Doom. Lean even runs *on* the model while checking a proof *about* the model.

That last one is the real flex. To prove code correct "down to the bytes", you first need a mathematically precise description of the machine. They built one.

## What the viral version missed

Here's the part that matters, and it's all in Anthropic's own README.

**1. The proof stops at a model of the computer, not the computer.**
The x86 and Linux model is *"tested, not proved"* against real hardware. It assumes the processor and kernel have no bugs and nobody pokes the program's memory from outside. Your proof is only as true as the model.

**2. Some of the toolchain is still trusted, not proven.**
The front end that turns Rattle source code into the compiler's internal form is trusted. AnTT itself is currently unverified. Anthropic says plainly that theorems about the compiler don't strictly carry over to the actual `rattle` executable.

**3. It's a research preview, not a product.**
The first line of the repo: *"Research preview. Not maintained and not accepting contributions."* It's not security audited. Building the compiler from scratch takes **four to six hours on 12 cores with 32 GiB of memory**. This is a statement of direction, not something your team ships on Monday.

**4. The "AI builds the wrong thing" problem has a name, and Anthropic lists it.**
The best line in the viral post was this: ask AI for a payments system that never charges a customer twice, and a system that rejects every payment satisfies the rule perfectly. True. That's the gap between **safety** ("nothing bad happens") and **liveness** ("something good eventually happens"). Rattle's README says it can prove termination but *"can't show liveness."* It's on their open-questions list, not hidden.

**5. Within a day, someone found bugs in a verified part.**
A compiler developer publicly reported three bugs in Rattle's formally verified parser. The proof still held, because the parser matched its spec. The spec just didn't say what its authors meant. *(Reported by an outside developer; I haven't seen Anthropic confirm or respond.)*

That's not a failure of Rattle. That's the whole lesson, demonstrated in 24 hours.

## The real bottleneck moved

Rattle doesn't remove the need for trust. It **moves** it.

Before: you trusted the code.
After: you trust the **spec**, the rules the code must obey.

And Anthropic names the hard part in its own open questions: *"How can we make contracts legible to human readers that aren't familiar with AnTT?"* If only a handful of people can read the rules, verification doesn't remove trust. It concentrates it.

## Why this matters if you build products

As a PM, this is the most interesting AI release of the month for me, and it's not because of Doom.

For twenty years, "write a clear spec" was the boring part of the job. In a world where AI writes the code and a checker proves it, **the spec becomes the product**. A vague requirement won't just cause a bug; it will be *mathematically guaranteed* to be implemented exactly as vaguely as you wrote it.

Three things I'd take away:

1. **Write requirements that include the good outcome, not just the bad one.** "Never charge twice" *and* "a valid payment succeeds."
2. **Treat specs like code.** Review them, test them against examples, and ask: "what's the dumbest system that satisfies this?"
3. **For India's IT and QA teams, this is the skill shift to watch.** When proofs replace a lot of testing, the valuable person is the one who can say precisely what "correct" means.

Rattle won't be in your stack next quarter. But the idea behind it will be in your job sooner than that.

**AI can now prove it did what you said. Your job is to make sure you said the right thing.**

---

### Sources
- Anthropic, Rattle repository and README (published 17 Dec 2026): https://github.com/anthropics/rattle
- Rattle threat model (trusted base, known holes): https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md
- Build requirements (4–6 hours, 32 GiB): https://github.com/anthropics/rattle/blob/main/rattle/README.md
- Parser bug reports, as covered by: https://dev.to/frankchu/3-bugs-in-a-verified-parser-rattles-spec-is-the-bug-nk2 (outside report, not confirmed by Anthropic)
- Coverage: Analytics India Magazine, https://analyticsindiamag.com/ai-news/anthropic-launches-rattle-a-new-programming-language-to-verify-ai-generated-code
