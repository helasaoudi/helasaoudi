<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Hela Saoudi, AI engineer and full-stack developer in Tunisia">
</picture>

I build tools that make AI systems easier to understand, and the web and mobile apps around them. Right now I'm working on **LLM Inspector**, an open-source command-line tool that shows what a running language model is doing with your GPU.

## LLM Inspector

**[The `htop` for LLM inference.](https://github.com/helasaoudi/llm-inspector)** Most monitors tell you a GPU is using 18 GB. This one tells you why, then estimates what quantization would save.

[![GitHub stars](https://img.shields.io/github/stars/helasaoudi/llm-inspector?style=flat-square&label=stars&color=d9822b)](https://github.com/helasaoudi/llm-inspector/stargazers)
[![PyPI version](https://img.shields.io/pypi/v/llm-inspector?style=flat-square&label=pypi&color=2b7fa8)](https://pypi.org/project/llm-inspector/)

```bash
pip install llm-inspector
llminspect ps
```

- Splits memory into weights, KV cache, workspace and activations
- Works with vLLM, Ollama, Hugging Face Transformers and custom PyTorch
- Labels every value as measured or projected, and shows where it came from
- **New in 0.7:** multi-GPU inspection, with vLLM tensor-parallel workers grouped in one report

<a href="https://github.com/helasaoudi/llm-inspector">
  <img src="https://raw.githubusercontent.com/helasaoudi/llm-inspector/main/docs/assets/llm-inspector-demo.gif" width="620" alt="LLM Inspector running in a terminal">
</a>

## Other projects

- **[My Security](https://github.com/helasaoudi/My-security):** an interactive map of safety levels across Greater Tunis, with advice for each area. *PHP, JavaScript, Leaflet*
- **[Music Genre Classification](https://github.com/helasaoudi/Music-Genre-Classification):** predicts a track's genre from its audio features, comparing bagging, random forest and XGBoost. *Python, scikit-learn*
- **[Diamond Price Prediction](https://github.com/helasaoudi/Diamond_Price_Pridiction):** estimates diamond prices from carat, cut, color and clarity. *Python, scikit-learn, XGBoost*
- **Machine Failure Prediction:** detects machine failures and shows them on a dashboard. *Python, Flask*
- **Student Mobile App:** housing, jobs and student life in one place.
- **Solar Innovation Project:** sustainable technology for rural areas.

## My year on GitHub

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg">
  <img src="./assets/metrics-light.svg" width="100%" alt="Contributions, streaks, stars and languages for the past year">
</picture>

## What I work with

**AI and data:** Python, PyTorch, scikit-learn, XGBoost, vLLM, Ollama<br>
**Backend:** Java, Spring Boot, FastAPI, Flask<br>
**Frontend:** JavaScript, React, Angular<br>
**Tooling:** GitHub Actions, pytest, Docker

## Get in touch

Questions about LLM Inspector are welcome in its [issues](https://github.com/helasaoudi/llm-inspector/issues). For anything else, email [helasaoudi024@gmail.com](mailto:helasaoudi024@gmail.com).
