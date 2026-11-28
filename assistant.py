"""TF-IDF retrieval assistant. Answers are grounded in the editable FAQ corpus below."""
FAQS = [
    ("Who are you?", "I am the portfolio owner, a B.Tech student specializing in Artificial Intelligence and Machine Learning. Replace this sample profile with your details."),
    ("What technologies do you know?", "The sample skill set includes Python, HTML5, CSS3, JavaScript, SQL and introductory machine learning. See the Skills section for the current list."),
    ("Tell me about your projects.", "The Projects section presents selected web development, analytics and NLP projects with descriptions and technology stacks."),
    ("How can I contact you?", "Use the contact form at the bottom of this page. Include your name, email address and a short message."),
    ("Can I view your resume?", "Add your PDF resume as static/files/resume.pdf and use the Resume link in the navigation."),
    ("What is your education?", "The sample profile is for a B.Tech student in Artificial Intelligence and Machine Learning. Update the About section with your institution and academic details.")
]

def answer_question(question):
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        questions = [q for q, _ in FAQS]
        vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        matrix = vectorizer.fit_transform(questions + [question])
        scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
        best = int(scores.argmax())
        if scores[best] < 0.12:
            return "I don't have that information yet. Please use the contact form for a specific enquiry."
        return FAQS[best][1]
    except ImportError:
        q = set(question.lower().split())
        best = max(FAQS, key=lambda item: len(q.intersection(set(item[0].lower().split()))))
        return best[1] if q.intersection(set(best[0].lower().split())) else "I don't have that information yet. Please use the contact form."
