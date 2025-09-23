# setup_nltk.py
import nltk

required_corpora = [
    'stopwords',
    'punkt',
    'wordnet',
    'omw-1.4',
    'averaged_perceptron_tagger'
]

for corpus in required_corpora:
    try:
        nltk.data.find(f'corpora/{corpus}')
        print(f"✅ {corpus} is already downloaded.")
    except LookupError:
        print(f"📥 Downloading {corpus}...")
        nltk.download(corpus)

print("🎉 NLTK setup complete!")