# Storage Estimator - Feature Version

## Purpose
A Python program that estimates how much storage a set of files needs
(in MB and GB), how much extra storage is needed for backup copies, and
the ideal time to upload them at a given internet speed. Built for CS-117
Introduction to ICT (Lab 10) and used in Lab 11 to practise Git and GitHub.

## How to Run
1. Install Python 3.
2. Open a terminal in this folder.
3. Run:

       python storage_estimator.py

4. Enter your name, number of files, average file size (MB), upload speed
   (Mbps) and number of backup copies when prompted.

## Example Input / Output
Input:

    Enter your name: Ali
    Enter number of files: 100
    Enter average file size in MB: 5
    Enter upload speed in Mbps: 20
    Enter number of backup copies: 3

Output:

    -----STORAGE ESTIMATOR-----
    Student: Ali
    Total storage (MB): 500.0
    Approx. total storage (GB): 0.48828125
    Storage for backup copies (MB): 1500.0
    Storage for backup copies (GB): 1.46484375
    Ideal transfer time (seconds): 200.0
    Ideal transfer time (minutes): 3.3333333333333335

## Author
- Name: Uzair Hassan
- Roll No: 594915
- Course: CS-117 Introduction to ICT