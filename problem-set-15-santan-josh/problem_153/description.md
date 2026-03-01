## Problem: File Extension Extractor

### Description
Write a program that reads filenames and prints the file extension for each one. The file extension is the part of the filename after the last period. All filenames are guaranteed to have an extension.

### Input Format
First line: N (number of filenames)
Next N lines: Each line contains a filename with at least one period

### Output Format
Print the file extension for each filename, one per line

### Examples

---
Input:
```
3
document.pdf
photo.jpg
script.py
```
Output:
```
pdf
jpg
py
```

---
Input:
```
4
archive.tar.gz
notes.txt
presentation.pptx
spreadsheet.xlsx
```
Output:
```
gz
txt
pptx
xlsx
```

---
Input:
```
3
script.js
style.css
page.html
```
Output:
```
js
css
html
```

---
Input:
```
5
video.mp4
music.mp3
data.csv
image.png
backup.zip
```
Output:
```
mp4
mp3
csv
png
zip
```

---
Input:
```
4
report.final.docx
index.html
config.json
setup.sh
```
Output:
```
docx
html
json
sh
```
