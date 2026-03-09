# AI SQL Assistant

A natural language to SQL generator powered by a local LLM.

Users can describe a query in plain English and the system generates the corresponding SQL statement.

## Features

* Convert English queries to SQL
* Works with defined database schema
* Runs locally using Ollama

## Technologies Used

* Python
* Ollama
* Llama3

## Project Structure

ai_sql_assistant
├── main.py
└── requirements.txt

## Installation

Install dependencies:

pip install -r requirements.txt

Download the model:

ollama pull llama3

## Run the Project

python main.py

## Example Usage

User Input:
Show total revenue by customer

Generated SQL:

SELECT customer, SUM(revenue)
FROM sales
GROUP BY customer;

## Future Improvements

* Connect to a real database
* Execute generated queries
* Add query validation
