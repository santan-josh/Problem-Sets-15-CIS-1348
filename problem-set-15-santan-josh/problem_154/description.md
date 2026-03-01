## Problem: Extension Counter

### Description
Write a program that reads filenames and counts unique file extensions. The file extension is the part of the filename after the last period. Extensions should be treated as case-insensitive, and the output should display each unique extension in lowercase with its count, sorted in alphabetical order. All filenames are guaranteed to have an extension.

### Input Format
First line: N (number of filenames)
Next N lines: Each line contains a filename with at least one period

### Output Format
Print each unique extension in lowercase followed by a tab character and its count, one per line, sorted alphabetically by extension

### Examples

---
Input:
```
5
document.pdf
photo.PDF
script.py
notes.Pdf
archive.py
```
Output:
```
pdf	3
py	2
```

---
Input:
```
6
data.csv
report.TXT
notes.txt
backup.ZIP
config.Txt
archive.zip
```
Output:
```
csv	1
txt	3
zip	2
```

---
Input:
```
4
index.html
style.CSS
script.JS
page.HTML
```
Output:
```
css	1
html	2
js	1
```

---
Input:
```
7
video.mp4
music.MP3
image.png
audio.Mp3
photo.PNG
song.mp3
movie.MP4
```
Output:
```
mp3	3
mp4	2
png	2
```

---
Input:
```
3
config.json
setup.JSON
data.Json
```
Output:
```
json	3
```
