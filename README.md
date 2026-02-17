# ☁️ CloudCracker

**Professional Offensive Multi‑Cloud Security Auditing and Exploitation
Framework**

CloudCracker is a powerful offensive security framework designed for
**red teamers, penetration testers, and bug bounty hunters** to audit,
analyze, and simulate exploitation across:

-   Amazon Web Services (AWS)
-   Microsoft Azure
-   Google Cloud Platform (GCP)

It detects privilege escalation paths, misconfigurations, takeover
opportunities, and attack surfaces.

------------------------------------------------------------------------

## ✨ Features

### 🌩️ Multi‑Cloud Support

-   AWS IAM enumeration
-   AWS S3 takeover detection
-   AWS Lambda invocation testing
-   Azure RBAC and resource enumeration
-   Azure Storage analysis
-   GCP IAM enumeration
-   GCP Bucket takeover detection

### ⚔️ Offensive Capabilities

-   Privilege escalation detection
-   Misconfiguration discovery
-   Exploitation simulation
-   Attack surface enumeration
-   Risk analysis

### 📊 Professional Reporting

Export reports in:

-   JSON
-   Markdown
-   HTML
-   PDF

Includes structured findings and risk summaries.

### 🔌 Modular Plugin Architecture

-   Fully extensible plugin system
-   Easy custom attack module creation
-   Auto plugin loading

### 🐳 Deployment Ready

-   pip install support
-   Docker support
-   Cross‑platform compatible

------------------------------------------------------------------------

## 🚀 Installation

Clone repository:

``` bash
git clone https://github.com/yourusername/cloudcracker.git
cd cloudcracker
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Optional pip install:

``` bash
pip install .
```

------------------------------------------------------------------------

## 🔐 Authentication Setup

### AWS

``` bash
aws configure
```

### Azure

``` bash
az login
```

### GCP

``` bash
gcloud auth application-default login
```

------------------------------------------------------------------------

## 🛠️ Usage

Basic scan:

``` bash
python -m cloudcracker.main
```

Generate PDF report:

``` bash
python -m cloudcracker.main --report-format pdf
```

------------------------------------------------------------------------

## 📁 Project Structure

    cloudcracker/
    ├── core/
    ├── plugins/
    ├── reporting/
    ├── cli.py
    ├── main.py
    ├── tests/
    ├── reports/
    ├── Dockerfile
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

## 📊 Example Output

``` json
{
  "aws": {
    "admin_users": ["admin"],
    "public_buckets": ["data-bucket"]
  },
  "azure": {
    "resource_groups": ["prod"]
  },
  "gcp": {
    "owners": ["admin@gmail.com"]
  }
}
```

------------------------------------------------------------------------

## 🐳 Docker Usage

Build:

``` bash
docker build -t cloudcracker .
```

Run:

``` bash
docker run cloudcracker
```

------------------------------------------------------------------------

## ⚠️ Legal Disclaimer

For authorized penetration testing and research only.

Do NOT use without permission.

------------------------------------------------------------------------

## 👨‍💻 Author

Nciibi

------------------------------------------------------------------------

## ⭐ Contributing

Pull requests welcome.
