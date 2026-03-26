---
name: scaffold
description: Scaffold the complete ABCMI church chatbot project directory structure with all config files, empty directories, and __init__.py files.
user-invocable: true
allowed-tools: Bash, Write, Read, Glob
---

# Scaffold ABCMI Church Chatbot Project

Create the complete project directory structure for the ABCMI church chatbot. This sets up all folders, config files, and placeholder files.

## Steps

1. Read the `CLAUDE.md` file at the project root to get the full target file structure.

2. Create the following directory tree (create parent directories as needed):

```
ABCMI-CHURCH-AGENT/
├── data/prayer/
├── data/counseling/
├── data/feedback/
├── data/about/
├── data/services/
├── data/bible/
├── data/donations/
├── data/events/
├── data/ministry/
├── data/general/
├── data/system/patterns/
├── domain/prayer/
├── domain/counseling/
├── domain/feedback/
├── domain/about/
├── domain/services/
├── domain/bible/
├── domain/donations/
├── domain/events/
├── domain/ministry/
├── domain/general/
├── actions/prayer/
├── actions/counseling/
├── actions/feedback/
├── actions/bible/
├── actions/donations/
├── actions/events/
├── actions/ministry/
├── actions/services/
├── actions/about/
├── actions/general/
├── db/
├── docs/abcmi_faq/about/
├── docs/abcmi_faq/services/
├── docs/abcmi_faq/giving/
├── docs/abcmi_faq/ministries/
├── docs/abcmi_faq/spiritual_life/
├── prompts/
├── tests/e2e_test_cases/without_stub/prayer/
├── tests/e2e_test_cases/without_stub/counseling/
├── tests/e2e_test_cases/without_stub/services/
├── tests/e2e_test_cases/without_stub/events/
├── tests/e2e_test_cases/without_stub/ministry/
├── tests/e2e_test_cases/without_stub/bible/
├── tests/e2e_test_cases/without_stub/general/
```

3. Create `__init__.py` in every `actions/` subdirectory (including `actions/` itself).

4. Create `config.yml`:
```yaml
recipe: default.v1
language: en
assistant_id: abcmi-church-agent
pipeline:
- name: SearchReadyLLMCommandGenerator
  llm:
    model_group: openai-gpt-4o
  flow_retrieval:
    active: false
policies:
- name: FlowPolicy
- name: EnterpriseSearchPolicy
  vector_store:
    type: faiss
    source: ./docs
  llm:
    model_group: openai-gpt-4o
  embeddings:
    model_group: openai-embeddings
  check_relevancy: true
```

5. Create `endpoints.yml` with action module, NLG rephraser, and model groups.

6. Create `credentials.yml` with REST channel.

7. Create `pyproject.toml` with rasa-pro>=3.15 dependency.

8. Create `.env` with `OPENAI_API_KEY=your-key-here` placeholder.

9. Report a summary of all created files and directories.
