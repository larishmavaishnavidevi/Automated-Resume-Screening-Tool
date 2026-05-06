\# Automated Resume Screening Tool



An automated resume scanning and candidate matching tool built with a modular Python pipeline. Designed to speed up recruitment by screening resumes, extracting skills and experience, and generating candidate rankings.



\---



\## Features



\* \*\*File Parsing:\*\* Extracts clean text from `.pdf`, `.docx`, and text files.

\* \*\*NLP Processing \& Feature Building:\*\* Uses fuzzy search to normalize skills and identify relevant keywords.

\* \*\*Ranking System:\*\* Combines semantic overlap scores with business rules (minimum experience, must-have requirements) into a single metric.

\* \*\*Reporting Engine:\*\* Exports scores and status rankings to CSV.



\---



\## Tech Stack



\* \*\*Language:\*\* Python 3.11+

\* \*\*Libraries:\*\* `pandas`, `rapidfuzz`, `sentence-transformers`, `pdfminer.six`, `python-docx`



\---



\## Directory Layout



```text

Automated-Resume-Screening-Tool/

│

├── resumes/

│   ├── candidate\\\_1.txt

│   └── candidate\\\_2.txt

├── data/

│   └── job\\\_description.txt

├── src/

│   ├── \\\_\\\_init\\\_\\\_.py

│   ├── ingest.py

│   ├── extract.py

│   ├── features.py

│   └── rank.py

├── outputs/

│   └── rankings\\\_report.csv

├── requirements.txt

├── main.py

└── README.md

```



\---



\## Getting Started



1\. \*\*Clone the repository:\*\*

&#x20;  ```bash

&#x20;  git clone https://github.com/larishmavaishnavidevi/Automated-Resume-Screening-Tool.git

&#x20;  cd Automated-Resume-Screening-Tool

&#x20;  ```



2\. \*\*Create and activate a virtual environment:\*\*

&#x20;  ```cmd

&#x20;  # Windows Command Prompt

&#x20;  python -m venv venv

&#x20;  .\\venv\\Scripts\\activate



&#x20;  # macOS / Linux

&#x20;  python3 -m venv venv

&#x20;  source venv/bin/activate

&#x20;  ```



3\. \*\*Install the dependencies:\*\*

&#x20;  ```cmd

&#x20;  pip install -r requirements.txt

&#x20;  ```



4\. \*\*Execute the pipeline:\*\*

&#x20;  ```cmd

&#x20;  python main.py

&#x20;  ```



\---



\## Sample Output



The tool produces an output CSV in `outputs/rankings\\\_report.csv` containing final candidate matches.



```text

=== Modular Automated Resume Screening Application ===



Reading resumes from: C:\\\\Users\\\\K Larishma Vaishnavi Devi\\\\Automated-Resume-Screening-Tool\\\\resumes



Processing complete! Results generated at outputs/rankings\\\_report.csv

Candidate            | Score    | Matched Skills  | Experience | Status      

\\--------------------------------------------------------------------------

candidate\\\_1.txt      | 0.233    | 2/3             | 4.0        | Shortlisted 

candidate\\\_2.txt      | 0.000    | 0/3             | 0.0        | Rejected    

```



\---



\## License



This project is licensed under the MIT License - open for portfolios and professional enhancements.

