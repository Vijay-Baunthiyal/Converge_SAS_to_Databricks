# 🚀 SAS to PySpark Migration Factory

An automated, multi-agent AI pipeline designed to modernize legacy SAS scripts into production-ready PySpark code. Using **CrewAI**, this project orchestrates a team of specialized AI agents—from analysts to QA engineers—to ensure logic parity and code quality.

---

## 📋 Table of Contents
* [System Architecture](#-system-architecture)
* [Project Structure](#-project-structure)
* [The Migration Team](#-the-migration-team)
* [Getting Started](#-getting-started)
* [Configuration](#-configuration)
* [Troubleshooting](#-troubleshooting)

---

## 🏗 System Architecture
The pipeline follows a sequential workflow:
1. **Analysis**: Parses SAS logic (DATA steps, PROCs, Macros).
2. **Design**: Maps SAS logic to PySpark DataFrame/SQL API.
3. **Implementation**: Generates the final Python module.
4. **Demo**: Builds a Gradio UI to showcase the conversion.
5. **Validation**: Writes unit tests to ensure parity.



## 📂 Project Structure
```text
.
├── config/
│   ├── agents.yaml       # Agent roles and backstories
│   └── tasks.yaml        # Task definitions and output paths
├── output/               # Generated migration artifacts
│   ├── app.py            # Gradio UI Demo
│   ├── migration.py      # Final PySpark Implementation
│   └── test_migration.py # Generated Unit Tests
├── crew.py               # CrewAI class definitions
└── main.py               # Entry point
```

## 🚀 Getting Started

# Converge Crew

Welcome to the Converge Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/converge/config/agents.yaml` to define your agents
- Modify `src/converge/config/tasks.yaml` to define your tasks
- Modify `src/converge/crew.py` to add your own logic, tools and specific args
- Modify `src/converge/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the converge Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

## Understanding Your Crew

The converge Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## Support

For support, questions, or feedback regarding the Converge Crew or crewAI.
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
