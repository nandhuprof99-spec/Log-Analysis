Log Analysis and Attack Timeline

Project Description

The Log Analysis and Attack Timeline project focuses on analyzing Windows security logs to identify suspicious login activities and monitor authentication events. It uses Python to process log files, detect failed login attempts, and organize security events based on timestamps. This project supports basic digital forensics and incident investigation by providing a structured view of system login activities.
Objectives

- To analyze Windows security log files using Python.
- To identify failed login attempts and suspicious authentication activities.
- To generate an attack timeline based on event timestamps.
- To support basic digital forensic investigation and incident analysis.

Tools and Technologies Used

- Programming Language: Python
- Code Editor: Visual Studio Code
- Operating System: Windows
- Log Analysis: Windows Event Viewer
- Scripting: PowerShell
- Log Formats: CSV, EVTX, TXT
Project Workflow

1. Collect Windows security logs using Windows Event Viewer.
2. Export the login events into CSV and EVTX formats.
3. Use Python scripts to read and process the collected log files.
4. Identify failed login attempts using Event ID 4625.
5. Analyze login activities based on timestamps.
6. Generate an attack timeline and investigation report.

Working Principle

The project collects Windows authentication logs and processes them using Python. It identifies failed login events, organizes security activities based on timestamps, and generates reports to support security investigation.
Installation and Execution

Requirements

- Python 3.x
- Windows Operating System
- Visual Studio Code

Steps to Run

1. Download or clone this GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python is installed.
4. Open the VS Code terminal.
5. Run the Python analysis script:

python combined_log_analysis.py

6. View the generated log analysis results and attack timeline reports.

Note: Ensure the required log files are available in the correct folder before running the script.
Results and Output

- Successfully collected and processed Windows security log files.
- Identified failed login attempts using Event ID 4625.
- Organized security events based on timestamps.
- Generated an attack timeline report.
- Created investigation reports to support security analysis.

Conclusion

The project successfully demonstrates Windows security log analysis using Python. It helps identify failed login activities and organize security events into a timeline. This project provides practical knowledge of log analysis, digital forensics, and basic incident investigation.

Future Scope

The project can be enhanced by integrating real-time log monitoring, automated security alerts, graphical dashboards, and advanced suspicious activity detection techniques.
Project Screenshots

1. Python Code
![Python Code](screenshots/screenshot1.png)

2. Python Execution
![Python Execution](screenshots/screenshot2.png)

3. Windows Event Viewer
![Event Viewer](screenshots/screenshot3.png)

4. Failed Login Detection
![Failed Login Detection](screenshots/screenshot4.png)

5. Attack Timeline
![Attack Timeline](screenshots/screenshot5.png)

6. Investigation Report
![Investigation Report](screenshots/screenshot6.png)
