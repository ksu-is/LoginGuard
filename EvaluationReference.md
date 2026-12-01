
# Reference Project Evaluation

## Reference Project
failed-login-log-analyzer

## Testing Process
I cloned the reference repository using GitHub Desktop,
reviewed the Python code in Visual Studio Code, and ran
the program using Terminal on my Mac.

## Testing Results
The program ran successfully using the sample.log file.
It identified 10 failed login attempts across 4 unique
IP addresses. It also displayed usernames, IP addresses,
service types, and failed login counts.

## Issues Identified
No errors occurred during the initial test. However,
during code review, I noticed that the program uses
sample.log even when a different filename is provided.

## Application to LoginGuard
This reference project helped me understand how Python
can identify suspicious login activity. My LoginGuard
application will use CSV files, count failed attempts
by username, and flag accounts with three or more
failed login attempts.
