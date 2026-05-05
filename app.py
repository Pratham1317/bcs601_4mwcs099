from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def check_age():
    result = ""
    category = ""

    if request.method == "POST":
        try:
            age = int(request.form["age"])
            
            if age < 0:
                category = "Invalid Input"
                result = "Age cannot be a negative number."
            elif age < 18:
                category = "Minor"
                result = f"At {age} years old, the individual is legally classified as a Minor."
            elif age <= 60:
                category = "Adult"
                result = f"At {age} years old, the individual is classified as an Adult."
            else:
                category = "Senior Citizen"
                result = f"At {age} years old, the individual is classified as a Senior Citizen."
                
        except ValueError:
            category = "Error"
            result = "Please enter a valid whole number."

    # Using a clean, premium dark theme for the UI
    html_template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Demographic Classifier</title>
        <style>
            body {{ 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                background-color: #0f172a; 
                color: #e2e8f0; 
                display: flex; 
                justify-content: center; 
                align-items: center; 
                height: 100vh; 
                margin: 0; 
            }}
            .card {{ 
                background-color: #1e293b; 
                padding: 2.5rem; 
                border-radius: 12px; 
                box-shadow: 0 10px 25px rgba(0,0,0,0.5); 
                text-align: center; 
                width: 320px; 
                border: 1px solid #334155;
            }}
            h2 {{ margin-top: 0; color: #f8fafc; font-weight: 500; letter-spacing: 0.5px; }}
            input {{ 
                width: 100%; 
                padding: 12px; 
                margin: 15px 0; 
                border: 1px solid #475569; 
                border-radius: 6px; 
                background: #0f172a; 
                color: white; 
                box-sizing: border-box; 
                font-size: 16px;
            }}
            input:focus {{ outline: none; border-color: #3b82f6; }}
            button {{ 
                width: 100%; 
                padding: 12px; 
                background-color: #3b82f6; 
                color: white; 
                border: none; 
                border-radius: 6px; 
                cursor: pointer; 
                font-size: 16px;
                font-weight: 600;
                transition: background-color 0.2s;
            }}
            button:hover {{ background-color: #2563eb; }}
            .result-box {{ 
                margin-top: 25px; 
                padding: 15px; 
                border-radius: 8px; 
                background-color: #0f172a;
                border-left: 4px solid #3b82f6;
            }}
            .category-title {{ margin: 0 0 8px 0; color: #60a5fa; font-size: 1.2rem; }}
            .result-text {{ margin: 0; font-size: 0.9rem; color: #cbd5e1; line-height: 1.5; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Age Demographics</h2>
            <form method="post">
                <input type="number" name="age" placeholder="Enter age in years" required min="0" step="1">
                <button type="submit">Classify Category</button>
            </form>
            {f'''
            <div class="result-box">
                <h3 class="category-title">{category}</h3>
                <p class="result-text">{result}</p>
            </div>
            ''' if result else ''}
        </div>
    </body>
    </html>
    """
    return html_template

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)