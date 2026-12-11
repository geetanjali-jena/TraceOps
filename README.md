# TraceOps
### Autonomous AI-Powered Incident Investigation & Resolution System

TraceOps is an AI-powered incident investigation and resolution prototype designed to automate the analysis of software incidents using multiple specialized AI agents.

It investigates application incidents, identifies potential root causes, recommends solutions, and verifies recovery after simulated remediation, with human approval before execution.

## Key Features

- **Multi-Agent AI Architecture:** Uses specialized agents for incident triage, investigation, root cause analysis, and resolution.
- **AI-Powered Investigation:** Uses Google's Gemini API to analyze incident information.
- **ML-Based Anomaly Detection:** Uses Isolation Forest to identify unusual patterns in incident data.
- **Human-in-the-Loop Approval:** Requires human approval before simulated remediation.
- **Simulated Remediation:** Demonstrates incident resolution in a controlled environment.
- **Recovery Verification:** Checks whether the simulated service has recovered.
- **Interactive Dashboard:** Displays incident information, anomaly detection results, and investigation outcomes.

## System Architecture

```text

Application Incident Simulation
             |
             v
       Incident Logs
             |
             v
   Monitoring & ML Anomaly Detection
             |
             v
      LangGraph Orchestrator
             |
             v
        Triage Agent
             |
             v
    Investigation Agent
             |
             v
      Root Cause Agent
             |
             v
      Resolution Agent
             |
             v
       Human Approval
          /       \
      Reject     Approve
        |           |
        |           v
        |    Simulated Remediation
        |           |
        |           v
        |    Verification Agent
        |           |
        +-----------+
             |
             v
       Streamlit Dashboard

```
## AI Agents and Their Responsibilities

TraceOps uses five specialized AI agents to investigate and respond to software incidents.

| Agent | Responsibility |
|---|---|
| Triage Agent | Analyzes incoming incidents and determines their severity. |
| Investigation Agent | Examines incident logs and available metrics to gather evidence. |
| Root Cause Agent | Identifies the most likely cause based on the available evidence. |
| Resolution Agent | Recommends suitable solutions to resolve the incident. |
| Verification Agent | Checks whether the simulated remediation successfully restored service health. |

### Agent Workflow

The first four agents work together through LangGraph to investigate the incident and recommend a resolution. The system then requests human approval before simulated remediation. Finally, the Verification Agent checks the outcome.

## AI Agents

| Agent | Responsibility |
|---|---|
| Triage Agent | Classifies and prioritizes incidents |
| Investigation Agent | Examines incident details and evidence |
| Root Cause Agent | Identifies potential causes |
| Resolution Agent | Recommends corrective actions |
| Verification Agent | Checks simulated recovery |


## Technologies Used

| Technology | Purpose in TraceOps |
|---|---|
| Python | Core programming language for the project. |
| LangGraph | Orchestrates the multi-agent incident investigation workflow. |
| Gemini API | Powers AI agents for investigation, root cause analysis, and resolution recommendations. |
| Streamlit | Builds the interactive monitoring and investigation dashboard. |
| Pandas | Processes and analyzes incident log data. |
| Scikit-learn | Implements Isolation Forest for ML-based anomaly detection. |
| JSON | Stores simulated incident records in log files. |
| Git & GitHub | Version control and project hosting. |

## Technology Stack

- **Programming Language:** Python
- **AI Model:** Google Gemini API
- **Agent Orchestration:** LangGraph
- **Machine Learning:** Scikit-learn, Isolation Forest
- **Data Processing:** Pandas
- **Dashboard:** Streamlit
- **Backend Framework:** FastAPI
- **Version Control:** Git and GitHub

## Project Structure

```text
TraceOps/
│
├── agents/
│   ├── triage_agent.py
│   ├── investigation_agent.py
│   ├── root_cause_agent.py
│   ├── resolution_agent.py
│   └── verification_agent.py
│
├── app/
│   ├── anomaly_detector.py
│   ├── approval.py
│   ├── detector.py
│   ├── log_reader.py
│   ├── remediation.py
│   ├── simulator.py
│   └── workflow.py
│
├── logs/
│   └── application.log
│
├── dashboard.py
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/geetanjali-jena/TraceOps.git
cd TraceOps
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**5. Configure the Gemini API key**

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**6. Run the dashboard**

```bash
python -m streamlit run dashboard.py
```

## How It Works

1. The simulator generates application incident records.
2. Incident data is analyzed for unusual patterns using machine learning.
3. LangGraph coordinates the specialized AI agents.
4. The agents investigate the incident and recommend a resolution.
5. A human reviews and approves or rejects the proposed remediation.
6. The prototype simulates the remediation and checks the recovery status.

## Safety and Limitations

TraceOps is currently a prototype operating on simulated incident data. Remediation is simulated and does not modify real production infrastructure. Anomaly detection is an initial implementation and has not yet been validated for production use. Root cause conclusions depend on the evidence available in the incident logs.

## Author

**Geetanjali Jena**

B.Tech Computer Science and Engineering | 2027

GitHub: [geetanjali-jena](https://github.com/geetanjali-jena)

---

*TraceOps — Making incident investigation smarter through AI and automation.*

## Project Screenshots

### 1. Main Dashboard
![Main Dashboard](screenshots/image3.jpeg)

### 2. ML Anomaly Detection
![ML Anomaly Detection](screenshots/image2.jpeg)

### 3. Service Response Time
![Service Response Time](screenshots/image4.jpeg)

### 4. Incident Severity Distribution
![Incident Severity Distribution](screenshots/iamge5.jpeg)

### 5. AI Investigation
![AI Investigation](screenshots/image1.jpeg)


## Future Enhancements

- Integrate real-time monitoring with live application logs and metrics.
- Add support for PostgreSQL incident storage and historical analysis.
- Improve anomaly detection using larger and more diverse datasets.
- Integrate Docker for containerized deployment.
- Add automated incident notifications and reporting.
- Extend the system to support multiple application services.


## Example Incident Walkthrough

### Scenario: Database Connection Pool Exhaustion

1. **Incident Simulation:** The simulator generates a 503 Service Unavailable error.
2. **Anomaly Detection:** The ML model analyzes incident metrics and flags unusual behavior.
3. **AI Investigation:** The agents examine the available logs and metrics.
4. **Root Cause Analysis:** The system identifies database connection pool exhaustion as the likely cause based on the available evidence.
5. **Resolution Recommendation:** The Resolution Agent suggests corrective actions.
6. **Human Approval:** A human reviews and approves or rejects the proposed remediation.
7. **Verification:** If approved, simulated remediation runs and the Verification Agent checks the service status.

**Expected Outcome:** The dashboard displays the investigation results, approval decision, and verification status.
