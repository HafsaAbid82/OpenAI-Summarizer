from openai import OpenAI
import csv
client = OpenAI()
summaries = []
line_count = 0
try:
    with open("news.csv", mode= 'r', encoding='utf-8') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            line_count += 1
            article_text = (
                 f"title: {row['title']}. "
                 f"author: {row['author']}. "
                 f"date: {row['date']}"
                 f"description: {row['description']}"
                )
            response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": "You are a concise summarization assistant. Provide a brief summary."},
                    {"role": "user", "content": f"summarize the following article: {article_text}"}],
                    max_tokens=50,
            )
            summaries.append({
                "original_title": row['title'],
                "summary": response.choices[0].message.content
            })
    print("\n--- Summarization Complete ---")
    for item in summaries:
        print(f"\nOriginal Title: {item['original_title']}")
        print(f"Summary: {item['summary']}")
except Exception as e:
    # Improved error handling to show the specific error
    print(f"An error occurred: {e}")