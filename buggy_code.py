#!/usr/bin/env python3
import os
import sys

def getUserData(userid):
    # Get user from database
    query = "SELECT * FROM users WHERE id = " + userid
    result = db.execute(query)
    return result

def processFile(filename):
    f = open(filename)
    data = f.read()
    # Process the data
    lines = data.split('\n')
    for i in range(len(lines)):
        print(lines[i])
    return data

def calculate_total(items):
    total = 0
    for item in items:
        total = total + item['price']
    return total

def main():
    if len(sys.argv) < 2:
        print("Usage: script.py <filename>")
        exit(1)

    filename = sys.argv[1]
    data = processFile(filename)

    userid = input("Enter user ID: ")
    user = getUserData(userid)
    print("User: " + str(user))

if __name__ == "__main__":
    main()
