View this is Code pls

make sure to strucrture it perfectly else the nltk data errors will ruin ur soul
major project/
├── app.py                  ← ✅ THIS FILE
├── resume_parser.py        ← Must exist (see below)
├── matcher.py              ← Must exist
├── resume_dataset.csv      ← Your dataset
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── nltk_data/              ← ✅ AUTO-CREATED — NLTK data stored HERE
    └── script_nltk/
        ├── test_nltk/ #ty.py is just a testing file to test if the nltk data loads up
