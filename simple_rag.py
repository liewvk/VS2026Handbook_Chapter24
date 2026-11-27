documents = {
    'returns.txt': 'Returns are accepted within 14 days with a receipt.',
    'delivery.txt': 'Standard delivery takes three to five working days.',
    'support.txt': 'Support hours are Monday to Friday, 9 am to 5 pm.'
}
question = 'How long is standard delivery?'
query_words = set(question.lower().replace('?', '').split())
results = sorted(documents.items(),
    key=lambda item: len(query_words & set(item[1].lower().split())), reverse=True)
name, passage = results[0]
print('Selected source:', name)
print('Relevant context:', passage)

