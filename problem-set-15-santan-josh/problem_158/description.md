## Problem: Aggregate Memory Usage by Command

### Description
Write a program that reads ps-style process information and calculates the total memory usage for each command. The ps command is a Unix/Linux utility that displays information about active processes. For each unique command, calculate the total memory usage by summing the memory percentages of all instances of that command, then print the results in alphabetical order by command name.

### Input Format
First line: N (number of process entries)
Next N lines: Each line contains five space-separated fields: USER PID %CPU %MEM COMMAND

### Output Format
Print each unique command name followed by its total memory usage (rounded to one decimal place), separated by a space, one per line, sorted in alphabetical order by command name

### Examples

---
Input:
```
5
root 1 0.5 2.1 init
john 123 1.2 12.3 python
alice 456 2.5 18.8 vim
john 789 0.8 8.2 bash
root 234 1.0 5.1 sshd
```
Output:
```
bash 8.2
init 2.1
python 12.3
sshd 5.1
vim 18.8
```

---
Input:
```
6
admin 100 2.5 10.0 apache
admin 101 2.3 9.5 apache
admin 102 2.1 8.8 apache
webuser 200 1.5 3.2 nginx
webuser 201 0.8 2.5 nginx
cache 300 1.1 5.5 redis
```
Output:
```
apache 28.3
nginx 5.7
redis 5.5
```

---
Input:
```
7
sarah 500 0.8 10.5 firefox
mike 501 3.5 12.2 chrome
sarah 502 0.3 8.1 terminal
emma 503 2.1 15.6 vim
mike 504 0.9 11.3 chrome
sarah 505 1.2 5.4 firefox
tom 506 0.4 11.2 bash
```
Output:
```
bash 11.2
chrome 23.5
firefox 15.9
terminal 8.1
vim 15.6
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
mysql 80.5
redis 12.8
```

---
Input:
```
6
user1 1000 5.2 18.5 compile
user2 1001 3.1 19.8 docker
user3 1002 1.8 17.2 nodejs
user1 1003 2.5 15.8 compile
user2 1004 1.2 8.5 docker
user3 1005 0.9 6.2 nodejs
```
Output:
```
compile 34.3
docker 28.3
nodejs 23.4
```

---
Input:
```
1
system 1 5.0 1.5 systemd
```
Output:
```
systemd 1.5
```
