import nltk
import ssl

# ✅ FIX: Bypass SSL certificate issue
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# ✅ DOWNLOAD ALL REQUIRED NLTK DATA
print("📥 Ensuring NLTK data is downloaded...")
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)  # 👈 NEW REQUIRED RESOURCE
print("✅ NLTK data ready.")

# ✅ NOW import everything else
from flask import Flask, render_template, request
import pandas as pd
import os
from resume_parser import extract_resume_data_from_text
from matcher import calculate_similarity

# ... REST OF YOUR CODE ...

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'resume'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ✅ Load dataset once at startup — with fallback if missing
DATASET_PATH = 'resume_dataset.csv'
try:
    df = pd.read_csv(DATASET_PATH)
    print(f"✅ Loaded {len(df)} resumes from dataset.")
except FileNotFoundError:
    df = pd.DataFrame(columns=['Category', 'Resume'])  # Fallback empty DF
    print("⚠️  Dataset not found. Please place 'resume_dataset.csv' in root folder.")

@app.route('/')
def index():
    categories = df['Category'].dropna().unique().tolist() if not df.empty else []
    return render_template('index.html', categories=categories)

@app.route('/upload', methods=['POST'])
def upload_resumes():
    job_desc = request.form['job_description'].strip()
    selected_category = request.form.get('category', '').strip()

    if not job_desc:
        return "❌ Please provide a job description.", 400

    # Filter by category if selected
    filtered_df = df
    if selected_category and selected_category != "All Categories" and not df.empty:
        filtered_df = df[df['Category'] == selected_category]

    results = []

    for idx, row in filtered_df.iterrows():
        raw_resume_text = row['Resume'] if 'Resume' in row else ""
        category = row['Category'] if 'Category' in row else "Unknown"
        candidate_id = idx + 1  # 1-based index

        # Clean resume text
        cleaned_resume, candidate_name = extract_resume_data_from_text(raw_resume_text, candidate_id)

        if not cleaned_resume:
            score = 0.0
            cosine = 0.0
            jaccard = 0.0
        else:
            score, cosine, jaccard = calculate_similarity(job_desc, cleaned_resume)

        results.append({
            'name': candidate_name,
            'category': category,
            'filename': f"Row {candidate_id}",
            'score': round(score * 100, 2),
            'cosine': round(cosine * 100, 2),
            'jaccard': round(jaccard * 100, 2)
        })

    # Sort by final score descending
    results.sort(key=lambda x: x['score'], reverse=True)

    categories = df['Category'].dropna().unique().tolist() if not df.empty else []
    return render_template(
        'index.html',
        results=results,
        job_desc=job_desc,
        categories=categories,
        selected_category=selected_category
    )

if __name__ == '__main__':
    app.run(debug=True)