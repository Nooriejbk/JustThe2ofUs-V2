from flask import Flask, render_template, request, session, redirect, url_for

# Create Flask application instance
app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for sessions

PROMPTS = [
    {
        'id' : 1,
        'prompt' : 'Your all-time favourite song'
    },
    {
        'id' : 2,
        'prompt' : 'Your guilty pleasure'
    },
    {
        'id' : 3,
        'prompt' : 'Makes you cry everytime'
    },
    {
        'id' : 4,
        'prompt' : 'Great song, not-so-great artist'
    },
    {
        'id' : 5,
        'prompt' : 'Reminds you of your ex'
    },
]

CHOSENPROMPT = 'Your all-time favourite song'

PLAYER1NAME = 'ApplestoApples'
PLAYER2NAME = 'BananasforMonkeys'


# Basic route
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/join')
def join():
    return render_template('join.html', player1name=PLAYER1NAME, player2name=PLAYER2NAME)

@app.route('/start')
def start():
    return render_template('start.html', player1name=PLAYER1NAME, player2name=PLAYER2NAME)

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/prompt')
def prompt():
    return render_template('prompt.html', prompts=PROMPTS, player1name=PLAYER1NAME, player2name=PLAYER2NAME)

@app.route('/selection', methods=['GET', 'POST'])
def selection():
    if request.method == 'POST':
        # Get the selected prompt ID from the form
        selected_prompt_id = int(request.form['prompt_id'])
        
        # Store it in the session for later use
        session['selected_prompt_id'] = selected_prompt_id
        
        # Find the prompt text based on the ID
        selected_prompt = next((p for p in PROMPTS if p['id'] == selected_prompt_id), None)
        if selected_prompt:
            session['selected_prompt_text'] = selected_prompt['prompt']
            chosenprompt = selected_prompt['prompt']
        # If no prompt is found, fall back to the default prompt
        else:
            chosenprompt = CHOSENPROMPT
    else:
        # For GET requests, use stored prompt or default
        chosenprompt = session.get('selected_prompt_text', CHOSENPROMPT)
    
    return render_template('selection.html', chosenprompt=chosenprompt, player1name=PLAYER1NAME, player2name=PLAYER2NAME)

@app.route('/sessend')
def sessend():
    return render_template('sessend.html', player1name=PLAYER1NAME, player2name=PLAYER2NAME)

@app.route('/sharing')
def sharing():
    # You can now access the stored prompt ID and text
    selected_prompt_id = session.get('selected_prompt_id')
    selected_prompt_text = session.get('selected_prompt_text', CHOSENPROMPT)
    
    return render_template('sharing.html', player1name=PLAYER1NAME, player2name=PLAYER2NAME, chosenprompt=selected_prompt_text)

@app.route('/waiting')
def waiting():
    return render_template('waiting.html')

if __name__ == '__main__':
    # Configure for Replit environment
    # Use 0.0.0.0 to bind to all interfaces (required for Replit)
    # Enable debug mode for development
    app.run(host='0.0.0.0', port=5000, debug=True)