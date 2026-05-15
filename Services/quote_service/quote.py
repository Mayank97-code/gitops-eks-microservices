from flask import Flask, jsonify, request
import random
import time

app = Flask(__name__)

# In-memory quotes database
QUOTES = [
    "The only way to do great work is to love what you do.",
    "DevOps is not a role, it's a culture.",
    "GitOps changes everything — Git as single source of truth.",
    "If it hurts, do it more often. - Jez Humble",
    "Containers are just processes with boundaries.",
    "Kubernetes is like an operating system for the datacenter.",
    "Observability > Monitoring — understand why, not just what.",
    "SLOs are the contracts between dev and ops."
]

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'quote'})

@app.route('/metrics')
def metrics():
    return jsonify({
        'service': 'quote',
        'quotes_served': 5000,
        'cache_hit_rate': 0.95
    })

@app.route('/quote')
def get_quote():
    """Return a random quote"""
    quote = random.choice(QUOTES)
    return jsonify({
        'quote': quote,
        'id': QUOTES.index(quote),
        'category': 'motivational'
    })

@app.route('/quote/random')
def random_quote():
    """Return multiple random quotes"""
    count = request.args.get('count', 1, type=int)
    count = min(count, 10)  # Max 10 quotes
    
    selected = random.sample(QUOTES, min(count, len(QUOTES)))
    return jsonify({
        'quotes': selected,
        'count': len(selected)
    })

@app.route('/quote/today')
def quote_of_day():
    """Consistent quote for the day based on date"""
    import datetime
    seed = datetime.datetime.now().strftime('%Y-%m-%d')
    random.seed(seed)
    quote = random.choice(QUOTES)
    random.seed()  # Reset seed
    return jsonify({
        'quote': quote,
        'date': datetime.datetime.now().strftime('%Y-%m-%d')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)