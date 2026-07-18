# Human Capital Optimization Platform: Attrition Diagnostics & Prescriptive Modeling

An end-to-end data science application built to model, evaluate, and predict employee turnover dynamics.

## 🛠️ Operational Deployment Instructions

### Prerequisites
Ensure your local environment configuration matches Python 3.9 through Python 3.11.

```bash
# Clone the project repository framework
git clone https://github.com/yourusername/Employee-Attrition-Analysis.git
cd Employee-Attrition-Analysis

# Construct isolation sandbox environments
python -m venv venv
source venv/bin/activate  # On Windows, implement: venv\Scripts\activate

# Install dependency configurations
pip install -r requirements.txt
```

### Execution Strategy
1. **Model Pipeline Construction:** Run the automated processing framework to ingest structural logs:
   ```bash
   python main.py
   ```
2. **Launch Interactive Dashboard Engine:**
   ```bash
   streamlit run dashboard/app.py
   ```
