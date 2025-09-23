import nltk
from nltk.corpus import stopwords

try:
    test_words = stopwords.words('english')[:5]
    print(f"✅ NLTK Stopwords Loaded: {test_words}")
except Exception as e:
    print(f"❌ Failed to load stopwords: {e}")
    print("Run: import nltk; nltk.download('stopwords')")