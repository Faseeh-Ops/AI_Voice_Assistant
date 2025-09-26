# Simple AI/ML Topics Chatbot
# Beginner-friendly, runs in terminal

# --- Topic database ---
topics = {
    "beginner": [
        "What is Artificial Intelligence?",
        "Types of AI: Narrow, General, Superintelligent AI",
        "Difference between AI, ML, and Deep Learning",
        "Supervised vs Unsupervised Learning",
        "Train-Test Split and Cross-Validation",
        "Linear Regression",
        "Logistic Regression",
        "K-Nearest Neighbors (KNN)",
        "Decision Trees",
        "Basic Clustering: K-Means",
        "Numpy, Pandas, and Matplotlib Basics"
    ],
    "intermediate": [
        "Overfitting vs Underfitting",
        "Bias-Variance Tradeoff",
        "Feature Engineering and Selection",
        "Regularization (L1, L2)",
        "Evaluation Metrics: ROC-AUC, Confusion Matrix",
        "Support Vector Machines (SVM)",
        "Random Forests and Gradient Boosting",
        "Principal Component Analysis (PCA)",
        "Naïve Bayes Classifier",
        "Backpropagation",
        "Model Deployment Basics (Flask/Streamlit)"
    ],
    "advanced": [
        "Convolutional Neural Networks (CNNs)",
        "Recurrent Neural Networks (RNNs) and LSTMs",
        "Transformers and Attention Mechanisms (e.g., BERT, GPT)",
        "Transfer Learning and Fine-Tuning",
        "Generative Adversarial Networks (GANs)",
        "Reinforcement Learning (Q-Learning, Deep Q-Networks)",
        "Ensemble Learning (Stacking, Bagging, Boosting)",
        "Autoencoders and Dimensionality Reduction",
        "MLOps and Continuous Deployment",
        "Ethical AI, Fairness, and Bias Mitigation"
    ]
}

# --- Simple explanations (you can expand these) ---
explanations = {
    "What is Artificial Intelligence?": "AI is the simulation of human intelligence in machines that can perform tasks like reasoning, learning, and problem-solving.",
    "Linear Regression": "A supervised ML algorithm that models the relationship between a dependent variable and one or more independent variables by fitting a straight line.",
    "Convolutional Neural Networks (CNNs)": "A type of deep learning model particularly good at processing images by using convolutional layers to detect features."
}


# --- Chatbot logic ---
def get_level():
    while True:
        level = input("Choose a level (Beginner/Intermediate/Advanced): ").strip().lower()
        if level in topics:
            return level
        print("Invalid choice. Please enter Beginner, Intermediate, or Advanced.")


def chatbot():
    print("Welcome to the AI/ML Topics Chatbot!")
    level = get_level()
    print(f"\nYou chose {level.capitalize()} level.")
    print("Ask me about topics, or type 'list' to see all topics, or 'quit' to exit.\n")

    while True:
        user = input("You: ").strip()
        if user.lower() == "quit":
            print("Goodbye!")
            break
        elif user.lower() == "list":
            print("\nAvailable topics:")
            for t in topics[level]:
                print(f"- {t}")
            print()
        else:
            matched = [t for t in topics[level] if user.lower() in t.lower()]
            if matched:
                for m in matched:
                    answer = explanations.get(m, f"{m} is a topic in {level} AI/ML. (Add detailed explanation here!)")
                    print(f"Bot: {answer}")
            else:
                print("Bot: Sorry, I can only discuss the topics in your chosen level. Type 'list' to see them.")


if __name__ == "__main__":
    chatbot()
