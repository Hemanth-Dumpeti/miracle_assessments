import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer


def summarize_ticket(description):

    if not description or not description.strip():
        return "No issue description provided."

    sentences = re.split(
        r'(?<=[.!?])\s+',
        description.strip()
    )

    if len(sentences) <= 2:
        return description.strip()

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(sentences)

    sentence_scores = tfidf_matrix.sum(axis=1)

    scored_sentences = []

    for index, sentence in enumerate(sentences):

        score = float(sentence_scores[index, 0])

        scored_sentences.append(
            (score, index, sentence)
        )

    important_sentences = sorted(
        scored_sentences,
        key=lambda item: item[0],
        reverse=True
    )[:2]

    important_sentences.sort(
        key=lambda item: item[1]
    )

    summary = " ".join(
        sentence
        for score, index, sentence in important_sentences
    )

    return summary


with open("data/sample_tickets.json", "r") as file:
    tickets = json.load(file)


with open("output/summaries.txt", "w") as output_file:

    for ticket in tickets:

        result = summarize_ticket(ticket["description"])

        report = (
            f"Ticket ID: {ticket['ticket_id']}\n"
            f"Requester: {ticket['requester']}\n"
            f"Summary: {result}\n"
            + "-" * 40 + "\n"
        )

        print(report)

        output_file.write(report)


print("All summaries saved successfully!")
