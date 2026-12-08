"""
R2 Challange of the Week

Write a program that allows the user to answer a series of 
questions.

These questions should be multiple choice questions 
(e.g. A, B, C, D).

When they have completed the quiz a score should be output 
to the screen (e.g. 5/5).
"""

score = 0


correct_answer = "Paris"
answer = input("What is the capital city of France? ")

if(answer == correct_answer):
    score = score + 1
