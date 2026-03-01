## Problem: String Block Rotation

### Description
Write a program that reads a string and generates all rotations where the last character moves to the front. Each rotation is formed by moving the last character of the previous string to the beginning. The output should include the original string followed by all rotations until returning to the original form.

### Input Format
Single line containing a string

### Output Format
Print each rotation on a separate line, starting with the original string

### Examples

---
Input:
```
apple
```
Output:
```
apple
eappl
leapp
pleap
pplea
```

---
Input:
```
abc
```
Output:
```
abc
cab
bca
```

---
Input:
```
hello
```
Output:
```
hello
ohell
lohel
llohe
elloh
```

---
Input:
```
xy
```
Output:
```
xy
yx
```

---
Input:
```
a
```
Output:
```
a
```
