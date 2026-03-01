## Problem: Aggregate CPU Usage by User

### Description
Write a program that reads ps-style process information and calculates the total CPU usage for each user. The ps command is a Unix/Linux utility that displays information about active processes. For each unique user, calculate their total CPU usage by summing the CPU percentages of all their processes, then print the results in descending order by total CPU usage.

### Input Format
First line: N (number of process entries)
Next N lines: Each line contains five space-separated fields: USER PID %CPU %MEM COMMAND

### Output Format
Print each unique username followed by their total CPU usage (rounded to one decimal place), separated by a space, one per line, sorted in descending order by total CPU usage

### Examples

---
Input:
```
5
root 1 0.5 0.1 init
john 123 1.2 0.3 python
alice 456 2.5 0.8 vim
john 789 0.8 0.2 bash
root 234 1.0 0.1 sshd
```
Output:
```
alice 2.5
john 2.0
root 1.5
```

---
Input:
```
3
admin 100 2.5 1.0 apache
admin 101 2.3 0.9 apache
admin 102 2.1 0.8 apache
```
Output:
```
admin 6.9
```

---
Input:
```
7
sarah 500 0.8 0.5 firefox
mike 501 3.5 1.2 chrome
sarah 502 0.3 0.1 terminal
emma 503 2.1 0.6 vim
mike 504 0.9 0.3 python
sarah 505 1.2 0.4 emacs
tom 506 0.4 0.2 bash
```
Output:
```
mike 4.4
sarah 2.3
emma 2.1
tom 0.4
```

---
Input:
```
1
system 1 5.0 1.5 systemd
```
Output:
```
system 5.0
```

---
Input:
```
6
user2 1001 3.1 1.5 docker
user1 1000 5.2 2.1 compile
user3 1002 1.8 0.9 nodejs
user1 1003 2.9 1.8 mysql
user2 1004 0.5 0.3 nginx
user3 1005 0.2 0.1 redis
```
Output:
```
user1 8.1
user2 3.6
user3 2.0
```
