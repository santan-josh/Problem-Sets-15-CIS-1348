## Problem: Process Kill Filter

### Description
Write a program that reads ps-style process information and simulates the pkill command. The ps command is a Unix/Linux utility that displays information about active processes, and pkill kills all processes matching a given command name. Read the process list and a pkill command, then print the remaining processes after filtering out all instances of the specified command.

### Input Format
First line: N (number of process entries)
Next N lines: Each line contains five space-separated fields: USER PID %CPU %MEM COMMAND
Last line: "pkill" followed by a space and the command name to kill

### Output Format
First line: the count of remaining processes
Following lines: each remaining process in the original order, with the same five space-separated fields

### Examples

---
Input:
```
5
root 1 0.5 2.1 chrome
john 123 1.2 12.3 firefox
alice 456 2.5 18.8 firefox
john 789 0.8 8.2 chrome
root 234 1.0 5.1 excel
pkill chrome
```
Output:
```
3
john 123 1.2 12.3 firefox
alice 456 2.5 18.8 firefox
root 234 1.0 5.1 excel
```

---
Input:
```
6
admin 10 2.5 10.0 apache
cache 40 1.1 5.5 node
webuser 20 1.5 3.2 python
admin 30 2.1 8.8 bash
database 50 0.9 4.2 bash
admin 35 1.8 7.1 redis
pkill bash
```
Output:
```
4
admin 10 2.5 10.0 apache
cache 40 1.1 5.5 node
webuser 20 1.5 3.2 python
admin 35 1.8 7.1 redis
```

---
Input:
```
4
sarah 100 0.8 10.5 emacs
emma 300 2.1 15.6 vim
mike 200 3.5 12.2 nano
tom 150 1.2 8.8 nano
pkill vim
```
Output:
```
3
sarah 100 0.8 10.5 emacs
mike 200 3.5 12.2 nano
tom 150 1.2 8.8 nano
```

---
Input:
```
7
admin 5 2.5 10.0 nginx
cache 20 1.5 3.2 postgres
admin 10 2.3 9.5 mysql
database 25 0.8 2.5 docker
webuser 15 2.1 8.8 redis
cache 30 1.1 5.5 docker
admin 12 1.9 7.8 apache
pkill docker
```
Output:
```
5
admin 5 2.5 10.0 nginx
cache 20 1.5 3.2 postgres
admin 10 2.3 9.5 mysql
webuser 15 2.1 8.8 redis
admin 12 1.9 7.8 apache
```

---
Input:
```
5
system 500 0.5 2.0 sshd
user1 600 1.2 5.5 mysql
system 501 0.6 2.1 httpd
user2 700 0.9 3.8 nginx
user3 800 1.5 6.2 nginx
pkill nginx
```
Output:
```
3
system 500 0.5 2.0 sshd
user1 600 1.2 5.5 mysql
system 501 0.6 2.1 httpd
```
