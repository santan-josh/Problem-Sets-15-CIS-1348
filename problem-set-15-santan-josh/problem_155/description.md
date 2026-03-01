## Problem: Filter Image Files

### Description
Write a program that reads N filenames and prints only the image files with extensions png, jpg, or jpeg in alphabetical order. Extensions may appear in any combination of uppercase and lowercase letters.

### Input Format
First line: N (number of filenames)
Next N lines: Each line contains a filename

### Output Format
First line: The number of image files
Next lines: The image filenames in alphabetical order, one per line

### Examples

---
Input:
```
5
photo.jpg
document.pdf
vacation.PNG
report.txt
sunset.jpeg
```
Output:
```
3
photo.jpg
sunset.jpeg
vacation.PNG
```

---
Input:
```
4
cat.JPG
dog.Png
bird.JPEG
fish.GIF
```
Output:
```
3
bird.JPEG
cat.JPG
dog.Png
```

---
Input:
```
6
image1.jpg
data.csv
image2.Jpeg
config.json
photo.png
readme.md
```
Output:
```
3
image1.jpg
image2.Jpeg
photo.png
```

---
Input:
```
3
pic1.PNG
pic2.jpg
pic3.jpeg
```
Output:
```
3
pic1.PNG
pic2.jpg
pic3.jpeg
```

---
Input:
```
1
picture.jpg
```
Output:
```
1
picture.jpg
```