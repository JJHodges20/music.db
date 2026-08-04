Overview

This project demonstrates the fundamentals of working with SQLite databases in Python. The program creates a relational database for a music collection, stores artists and albums in separate tables, links them using a foreign key relationship, and retrieves the data using an SQL JOIN query.

Features

The program performs the following tasks:

Creates a SQLite database named music.db
Creates an artists table and an albums table
Defines a foreign key relationship between artists and albums
Inserts sample artist and album data using parameterized SQL queries
Retrieves albums and their corresponding artists using an SQL JOIN
Prints the results in a clean, readable format
Closes the database connection when finished
Learning Objectives

This project demonstrates the following concepts:

Connecting to a SQLite database with sqlite3
Creating database tables with SQL
Defining primary and foreign keys
Inserting records using parameterized queries (?)
Executing SQL queries
Using JOIN to combine related tables
Retrieving query results
Managing database connections and commits
Requirements
Python 3.x
Standard Python library (sqlite3)

No external packages are required.

Database Schema
Artists
Column	Type
id	INTEGER PRIMARY KEY AUTOINCREMENT
name	TEXT NOT NULL
genre	TEXT
Albums
Column	Type
id	INTEGER PRIMARY KEY AUTOINCREMENT
title	TEXT NOT NULL
year	INTEGER
artist_id	INTEGER (Foreign Key → artists.id)
Example Output

The program prints a list of albums along with their corresponding artists, for example:

Albums by artist:
  Adele — 21 (2011)
  Adele — 25 (2015)
  David Bowie — The Rise and Fall of Ziggy Stardust (1972)
  David Bowie — Heroes (1977)
  The Beatles — Revolver (1966)
  The Beatles — Abbey Road (1969)
Conclusion

This project provides hands-on experience with relational databases using SQLite. It demonstrates how to create tables, establish relationships with foreign keys, safely insert data using parameterized queries, and retrieve related information with SQL JOIN statements. These skills form the foundation for working with databases in full-stack applications and data-driven software.