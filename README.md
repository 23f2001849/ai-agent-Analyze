# Data Analysis Project

This project performs a simple data analysis on a CSV file and generates a JSON output.

## Project Structure
```
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── data.csv
├── execute.py
├── LICENSE
└── README.md
```

## Setup and Execution

### Prerequisites

- Python 3.x
- pip (Python package installer)

### Local Setup

1. Clone the repository:
```bash
git clone https://github.com/23f2001849/ai-agent-Analyze.git
cd ai-agent-Analyze
```

2. Install dependencies:
```bash
pip install ruff
```

3. Run the analysis script:
```bash
python execute.py
```

This will generate a result.json file in the project root.

## GitHub Actions CI/CD

The project includes a GitHub Actions workflow (.github/workflows/ci.yml) that automatically:

- Runs code quality checks using ruff.
- Executes the execute.py script.
- Verifies the creation of result.json.
- Deploys the result.json to GitHub Pages on the gh-pages branch.

## Deployment

- **Repository URL**: https://github.com/23f2001849/ai-agent-Analyze
- **Live Demo URL**: https://23f2001849.github.io/ai-agent-Analyze/

## License

This project is licensed under the MIT License - see the LICENSE file for details.
