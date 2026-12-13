# The Causal AI Interpreter — E18

[Français](README.fr.md) · [Data provenance](DATA.md) · [Quick audit](verify.py) · [Full archive replay](reproduce_full.py)

**From missing distinctions to continuation: a hybrid method for neural interpretation and intervention**

A bounded mechanistic-interpretability proof of concept from Causal Theory (CT), covering 149 research modules. The proposed method is to identify the distinction a question requires, neutralize nuisance variation relative to that function, isolate a sparse carrier, and test its transport and effect on continuation under independent guards. Reading a representation is not the same as being able to write to it.

## Results and boundaries

| Experiment | Result | Boundary |
|---|---|---|
| E11 functional neutralization | 198/300 → 224/300 joint recognitions; 31 gains, 5 losses | Retrospective, repeated observations; 17 of 26 net gains in round 1 |
| M132 sparse reader | 234/234, 8 of 1,536 coordinates (192× reduction) | Bounded reader dimensionality, not total model cost |
| M138 symbolic writing | 5/17 eligible flips at 32 coordinates, versus 1/17 random | Same five cases as logit comparator; no target donor; eligibility is reader/model agreement, not ground truth |
| M149 natural-language micro-test | 3/4 target answers reversed; 4/4 guards preserved; 1/2 joint successes | One known-donor pair; distributed and terminal intervention norms differ |
| M146 hybrid selection | 32/36 vs 31/36 best conventional fallback | Retrospective, not independent replication |

The E18 treatise is the full account. The lightweight data in this directory are selected fields from its audited outputs, not a replacement for the original experimental exports. No new inference is claimed here.

## Quick start — no model, GPU or dependencies

```bash
git clone https://github.com/mangarelic-cmd/CT-start-1.git
cd CT-start-1/research/causal-ai-interpreter
python verify.py
```

Recounts E11 paired correctness, M138 eligible reversals and signed shifts, and M149 target/guard outcomes using recorded global argmax IDs and margins. The quick audit is a deterministic arithmetic replay, not an independent replication.

## Method

1. **Geometry of Ideas:** find the missing distinction relative to observations already acquired.
2. **Primo Revisited:** combine genuinely necessary defect operators. With a positive-definite inner product and adjoint B*, ker(sum B*B) = intersection ker(B). Empirical thresholds are not automatically necessary defects.
3. **Energy Revisited:** estimate nuisance on calibration observations and use function-relative complements.
4. **Causal phonetics:** distinguish signal birth, transport, closure and manifestation; compare terminal and distributed patching.
5. **Guarded continuation:** verify target changes separately from protected functions, using conventional comparators and abstention when appropriate.

The component experiments do not establish a single integrated autonomous pipeline. The natural-language experiment uses Qwen2.5-1.5B-Instruct on CPU; requested revision is recorded but the loaded commit is not independently attested.

## Full scientific edition

The original E18 French and English PDFs, cumulative archive and separate inputs archive are identified by exact names and SHA-256 hashes in [archives.sha256](archives.sha256). Obtain those files from the author's E18 release; no unverified DOI is supplied. The full replay command is documented in [DATA.md](DATA.md). Large archives and PDF binaries are not committed to this lightweight Git directory.

## Research context

- Wang et al., *Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small* ([IOI](https://arxiv.org/abs/2211.00593)).
- Geiger et al., *Finding Alignments Between Interpretable Causal Variables and Distributed Neural Representations* ([DAS](https://arxiv.org/abs/2303.02536)).
- Huang et al., *RAVEL: Evaluating Interpretability Methods on Disentangling Language Model Representations* ([RAVEL](https://arxiv.org/abs/2402.17700)).

These are context, not direct benchmark comparisons. No world-priority, universal interpretability or state-of-the-art superiority claim is made.

Suggested citation: *The Causal AI Interpreter: From Missing Distinctions to Continuation*, scientific edition E18, CT research, repository path research/causal-ai-interpreter.
