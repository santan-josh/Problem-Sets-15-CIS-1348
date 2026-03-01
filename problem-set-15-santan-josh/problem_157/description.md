## Problem: System Memory Usage Monitor

### Description
Write a program that reads ps-style process information and monitors total system memory usage. The ps command is a Unix/Linux utility that displays information about active processes. Calculate the total memory usage by summing the memory percentages of all processes. Print "Critical!" if total usage exceeds 90%, "Warning!" if it exceeds 70% but not 90%, otherwise print "OK".

### Input Format
First line: N (number of process entries)
Next N lines: Each line contains five space-separated fields: USER PID %CPU %MEM COMMAND

### Output Format
Print one of three messages based on total memory usage: "Critical!", "Warning!", or "OK"

### Examples

---
Input:
```
5
root 1 0.5 0.1 init
john 123 1.2 12.3 python
alice 456 2.5 18.8 vim
john 789 0.8 8.2 bash
root 234 1.0 5.1 sshd
```
Output:
```
OK
```

---
Input:
```
4
admin 100 2.5 25.0 apache
admin 101 2.3 28.5 apache
admin 102 2.1 18.7 apache
webuser 200 1.5 3.2 nginx
```
Output:
```
Warning!
```

---
Input:
```
3
database 500 8.5 42.5 mysql
database 501 3.2 38.0 mysql
cache 502 1.1 12.8 redis
```
Output:
```
Critical!
```

---
Input:
```
6
sarah 500 0.8 10.5 firefox
mike 501 3.5 12.2 chrome
sarah 502 0.3 8.1 terminal
emma 503 2.1 15.6 vim
mike 504 0.9 11.3 python
tom 506 0.4 11.2 bash
```
Output:
```
OK
```

---
Input:
```
4
user1 1000 5.2 18.5 compile
user2 1001 3.1 19.8 docker
user3 1002 1.8 17.2 nodejs
user4 1003 2.5 15.8 build
```
Output:
```
Warning!
```

---
Input:
```
2
admin 2000 7.5 50.5 database
admin 2001 6.8 40.9 backup
```
Output:
```
Critical!
```
