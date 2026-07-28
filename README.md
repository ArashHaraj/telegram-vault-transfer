<div align="center">

# Telegram Vault Transfer

**Securely migrate your Telegram Saved Messages to another Telegram account using your own authorized Telegram session.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20development-orange?style=for-the-badge)
![License](https://img.shields.io/github/license/ArashHaraj/telegram-vault-transfer?style=for-the-badge)
![GitHub issues](https://img.shields.io/github/issues/ArashHaraj/telegram-vault-transfer?style=for-the-badge)
![Last Commit](https://img.shields.io/github/last-commit/ArashHaraj/telegram-vault-transfer?style=for-the-badge)
![Repo Size](https://img.shields.io/github/repo-size/ArashHaraj/telegram-vault-transfer?style=for-the-badge)

</div>

---

## 📖 Overview

Telegram Vault Transfer is an open-source Python application that helps users securely migrate the contents of their **Telegram Saved Messages** to another Telegram account.

The application authenticates using the user's own Telegram account through the official Telegram client API and forwards messages directly to a destination account specified by the user.

The primary objective of this project is to provide a reliable migration tool while following professional software engineering practices.

---

## ✨ Features

- 🔐 Secure Telegram authentication
- 💬 Transfer Saved Messages
- 🖼️ Media forwarding
- 📄 Document forwarding
- 🎵 Audio & Voice support
- 🎥 Video support
- 📊 Progress tracking
- 📝 Detailed logging
- 🔁 Resume interrupted transfers
- ⚡ Async implementation
- 🧩 Modular architecture

---

## 🚧 Project Status

> **This project is currently under active development.**

The repository is being built incrementally using GitHub Issues, Pull Requests, Code Reviews, and Semantic Versioning.

---

## 🎯 Goals

The goals of this project are:

- Build a practical Telegram migration tool
- Practice clean Python architecture
- Follow a professional GitHub workflow
- Improve software engineering skills
- Create a portfolio-quality open-source project

---

## 🎓 Learning Project

This repository is also a **personal learning project**.

Besides developing a functional application, the project focuses on practicing modern software engineering concepts such as:

- Clean Architecture
- SOLID Principles
- Async Programming
- Git Workflow
- GitHub Issues
- Pull Requests
- Code Reviews
- Semantic Versioning
- Documentation
- Testing
- Continuous Integration

The goal is not simply to finish the application, but to simulate the workflow of a real software development team.

---

## 🏗️ Planned Architecture

```
telegram-vault-transfer/

├── docs/
├── src/
│   ├── auth/
│   ├── transfer/
│   ├── services/
│   ├── models/
│   ├── cli/
│   ├── utils/
│   └── config/
│
├── tests/
├── scripts/
├── logs/
│
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── pyproject.toml
└── .env.example
```

---

## 🛣️ Roadmap

- [x] Repository initialization
- [ ] Project configuration
- [ ] Telegram authentication
- [ ] Read Saved Messages
- [ ] Destination validation
- [ ] Forward engine
- [ ] Media support
- [ ] Resume interrupted transfers
- [ ] CLI improvements
- [ ] Testing
- [ ] Stable Release (v1.0.0)

---

## 🛠️ Tech Stack

- Python 
- Telethon
- asyncio

## 🧪 Testing

Run the test suite from the repository root using the virtual environment:

```bash
./.venv/bin/python -m pytest
```

The project uses `pytest` with test discovery configured to scan the `tests/` directory and import production code from `src/`.

---

## ⚠️ Disclaimer

This project is intended for educational purposes and for helping users migrate **their own Telegram data**.

Users are responsible for complying with Telegram's Terms of Service and all applicable laws.

---

## 🤝 Contributing

Contributions, suggestions, bug reports, and feature requests are welcome.

Please read the **CONTRIBUTING.md** before submitting a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

See the **LICENSE** file for more information.