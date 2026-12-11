# Network Port Scanner & Auditor

Trainlyze Cyber Security Internship | Project 2  
Author: Pranita Sanap 

## Project overview

I built a Python tool that checks which TCP ports accept connections on my
laptop and saves the results to a CSV file.

## How I tested it

1. I started a local Python HTTP server with `py -m http.server 8000 --bind 127.0.0.1`.
2. In a second terminal, I ran `py port_scanner.py`.
3. I selected localhost, ports 7998 through 8002, and a 5-second timeout.
4. I saved the first report, stopped the server with Ctrl + C, and repeated
   the scan using the same settings.

## Results

| TCP port | Server running | Server stopped |
|---|---|---|
| 7998 | Closed | Closed |
| 7999 | Closed | Closed |
| 8000 | Open | Closed |
| 8001 | Closed | Closed |
| 8002 | Closed | Closed |

Only port 8000 changed between the two scans. This showed that the scanner
detected when my local HTTP server started and stopped accepting connections.

## Screenshots and reports

### Server running
![Scan showing port 8000 open](screenshot/server_running.png)

[View the first CSV report](scan_server_running.csv)

### Server stopped
![Scan showing port 8000 closed](screenshot/server_stopped.png)

[View the second CSV report](scan_server_stopped.csv)

## Defensive recommendation

For a test that only needs my laptop, I bind the server to 127.0.0.1 and
stop it when I finish.