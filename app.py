from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "exam_secret_key"

# 5 General Knowledge Questions
questions = [
    {
        'question': "What is the capital of France?",
        'options': {'A': 'Berlin', 'B': 'Madrid', 'C': 'Paris', 'D': 'Lisbon'},
        'answer': 'C'
    },
    {
        'question': "Which planet is known as the Red Planet?",
        'options': {'A': 'Earth', 'B': 'Mars', 'C': 'Jupiter', 'D': 'Venus'},
        'answer': 'B'
    },
    {
        'question': "Who wrote the national anthem of India?",
        'options': {'A': 'Bankim Chandra Chatterjee', 'B': 'Subhash Chandra Bose', 'C': 'Rabindranath Tagore', 'D': 'Mahatma Gandhi'},
        'answer': 'C'
    },
    {
        'question': "Which gas is most abundant in Earth’s atmosphere?",
        'options': {'A': 'Oxygen', 'B': 'Carbon Dioxide', 'C': 'Nitrogen', 'D': 'Hydrogen'},
        'answer': 'C'
    },
    {
        'question': "How many continents are there on Earth?",
        'options': {'A': '5', 'B': '6', 'C': '7', 'D': '8'},
        'answer': 'C'
    }
]

# Store user performance as a dictionary {username: (score, accuracy)}
users_scores = {}

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        session['username'] = username
        return redirect(url_for('quiz'))
    return render_template('login.html')


@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if request.method == 'POST':
        username = session.get('username')
        score = 0

        for i, q in enumerate(questions):
            selected = request.form.get(f'q{i}')
            if selected and selected.upper() == q['answer']:
                score += 1

        total_questions = len(questions)
        accuracy = (score / total_questions) * 100

        # Save both score and accuracy for the user
        users_scores[username] = (score, accuracy)

        return redirect(url_for('leaderboard'))

    return render_template('quiz.html', questions=questions)


@app.route('/leaderboard')
def leaderboard():
    # Sort users based on accuracy in descending order
    sorted_scores = sorted(users_scores.items(), key=lambda x: x[1][1], reverse=True)
    return render_template('leaderboard.html', scores=sorted_scores)

if __name__ == '__main__':
    app.run(debug=True)
