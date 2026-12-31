# The Curious Generalist

I’m not a doctor or a medical professional. I started this notebook because I’m curious about what we might discover by asking questions across different fields. I’m using AI to help me learn, check claims and spot connections I might otherwise miss.

Medicine is where I’m starting. A question might take me into physics, chemistry, gastronomy, astrophysics, electrical engineering or a field I’ve never heard of. Each is worth exploring in its own right.

I’ll share things that catch my attention and keep track of what changes my mind. When two ideas seem connected, I’ll ask what they really have in common, where the comparison breaks down and what evidence would help me decide.

These are learning notes. They can contain mistakes. I welcome corrections, especially from people who work in the fields I’m exploring.

## First question · What counts as recovery?

**First release · AI-assisted literature review · No independent expert review yet**

Start with [What counts as recovery?](001-outcomes.md), a comparison of herpes simplex, colon cancer, polycystic ovary syndrome and Ebola disease. The first finding concerns how to interpret studies. We have no original clinical or sequencing results and make no claim of a new cure.

## Myth vs. Reality

[Explore the claim checks](Myth-vs-Reality.md). I’ll bring questions from things I read, watch or hear. Some answers will stay open until stronger evidence comes along.

## Help audit the evidence

1. Choose a claim in the [evidence table](evidence.csv) and follow its source link.
2. Check the population, time period, numbers and interpretation. Look for a stronger source or an alternative explanation.
3. [Open a review issue](https://github.com/akolaboni/ai-for-humanity/issues/new/choose) or propose a correction through a pull request. Cite a paper, table or figure where possible. Please keep personal medical information out of public comments.

[Methods and correction policy](METHODS.md) explain how we distinguish established observations from new questions. This project is educational and does not provide personal medical advice.

## The Common Thread

Start with [Hidden Signals](common-thread/hidden-signals/index.html) and [What does the immune system see?](common-thread/immune-recognition/index.html). [Read the source index](common-thread/README.md).

Explore connections across fields in the [interactive notebook](index.html). Open the HTML file locally. Try the data exercise, then copy a question for another AI and compare its reasoning. You can also use the [independent research prompt](REVIEW-PROMPT.md) on its own.

[Project credits](CREDITS.md) include OpenAI Codex for research and development assistance.

## Contributors

The human project lead sets the questions and editorial direction. OpenAI Codex coordinates the project and builds the interactive tools. The HSV persistence, cure evidence and clinical trials agents contributed separate literature reviews. The five dedicated medical topic chats continue the research. [See each contribution](CREDITS.md).

## Explore the homepage

Open [index.html](index.html) in a browser to choose a study by its artwork. Each picture uses the same data as the interactive view. The other fields section collects questions for future research.

To rebuild the notebook after editing the CSVs, prompts or [HTML template](src/template.html), run `python3 src/build.py` from the repository root. The script checks study totals and source links before writing the standalone HTML file.

## Medicine library

Read the [five topic collections](medicine/README.md) or explore the **Findings** section of each interactive study. Each collection includes one sourced summary per round, questions, corrections, evidence and a two-step review workflow. The complete working notes remain private.

- [Breast cancer](medicine/breast-cancer/README.md) · 1 dedicated round
- [Colon cancer](medicine/colon-cancer/README.md) · 9 rounds
- [Ebola](medicine/ebola/README.md) · 8 rounds
- [Herpes](medicine/herpes/README.md) · 5 rounds
- [PCOS and related questions](medicine/pcos/README.md) · 5 rounds

[Release changes](CHANGELOG.md) · [How we checked the evidence](METHODS.md)

## Investigations and audits

- [The Rabbit Hole](rabbit-hole/README.md) follows questions about automated research checks, chiropractic claims and carrying loads on the head.
- [Research Integrity](research-integrity/README.md) traces corrections and unresolved questions across the original four medical projects and the notebook as a whole.

Each collection includes source-linked findings, a CSV, open questions, qualifications and separate research and verification prompts. The two libraries have their own registers. An audit of an existing study does not add a second study to the evidence.

## Ghanaian Food Atlas

[Explore the map](food-atlas/index.html) · [Evidence, methods and prompts](food-atlas/README.md). The atlas covers five study locations and includes [street food and frying oil](food-atlas/index.html#frying). It separates sample results from exposure estimates and cancer outcomes.
