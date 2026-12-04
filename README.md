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
