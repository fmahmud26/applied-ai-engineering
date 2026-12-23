# applied-ai-engineering

I am a senior software engineer working with Java, Python, AWS, Kubernetes and
Terraform. I am moving into AI engineering. This repo is where I keep what I
learn and what I build on the way.

It is new. It has the tooling and a folder layout, and no projects yet.

## Focus areas

- Machine learning and deep learning
- LLMs, retrieval-augmented generation (RAG) and agents
- MLOps
- AI system design

## Layout

- `notes/`: short notes, one topic per file
- `notebooks/`: exploratory work
- `projects/`: one folder per project, started from `projects/_template/`
- `tests/`: checks on the repo itself

## Roadmap

Everything here is planned. The order may change.

- Planned: notes and notebooks on ML and deep learning fundamentals
- Planned: an LLM project with a written evaluation
- Planned: a RAG project
- Planned: an agent project
- Planned: deployment and monitoring for one of these projects
- Planned: AI system design notes

## Setup

You need Git, Make and [uv](https://docs.astral.sh/uv/). uv installs Python 3.12
if you do not have it. The first run downloads the hook tools, so it needs network
access.

```sh
make setup   # install dependencies and the Git hook
make lint    # ruff, secret scan, notebook output check
make test    # pytest
```

The secret scan looks at staged changes. It protects local commits and does not
scan history in CI.

## License

MIT. See [LICENSE](LICENSE).
