
AI_ML_INTERN_QUESTIONS = [

    # ==================================================
    # TECHNICAL - EASY (10)
    # ==================================================

    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Artificial Intelligence",
        "question": "What is Artificial Intelligence?",
        "expected_answer": "Artificial Intelligence is a field of computer science that develops systems capable of performing tasks that normally require human intelligence, such as reasoning, learning and decision-making."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Machine Learning",
        "question": "What is Machine Learning?",
        "expected_answer": "Machine Learning is a subset of AI that enables computers to learn patterns from data and make predictions or decisions without being explicitly programmed for every task."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Deep Learning",
        "question": "What is Deep Learning?",
        "expected_answer": "Deep Learning is a subset of Machine Learning that uses neural networks with multiple layers to learn complex patterns from large amounts of data."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Python",
        "question": "Why is Python widely used in Artificial Intelligence?",
        "expected_answer": "Python has simple syntax, extensive libraries such as NumPy, pandas, scikit-learn, TensorFlow and PyTorch, and a large community that supports AI development."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Supervised Learning",
        "question": "What is Supervised Learning?",
        "expected_answer": "Supervised Learning is a machine learning approach in which a model learns from labeled training data containing input features and their corresponding target outputs."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Unsupervised Learning",
        "question": "What is Unsupervised Learning?",
        "expected_answer": "Unsupervised Learning trains models using unlabeled data to discover hidden patterns, structures or groups, such as through clustering."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Classification",
        "question": "What is classification in Machine Learning?",
        "expected_answer": "Classification is a supervised learning task that predicts a discrete class or category, such as spam or not spam."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Regression",
        "question": "What is regression in Machine Learning?",
        "expected_answer": "Regression is a supervised learning task used to predict continuous numerical values, such as house prices or temperatures."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Dataset",
        "question": "What is the difference between training data and testing data?",
        "expected_answer": "Training data is used to teach the model, while testing data is kept separate to evaluate how well the trained model performs on unseen examples."
    },
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Neural Networks",
        "question": "What is an artificial neural network?",
        "expected_answer": "An artificial neural network is a computational model inspired by biological neural systems. It consists of interconnected layers of nodes that process information and learn patterns."
    },

    # ==================================================
    # TECHNICAL - MEDIUM (10)
    # ==================================================

    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Overfitting",
        "question": "What is overfitting, and how can you prevent it?",
        "expected_answer": "Overfitting occurs when a model learns training data too closely, including noise, and performs poorly on unseen data. It can be reduced using regularization, cross-validation, more training data, feature selection and early stopping."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Underfitting",
        "question": "What is underfitting in Machine Learning?",
        "expected_answer": "Underfitting occurs when a model is too simple to capture the underlying patterns in the data. It can be addressed by increasing model complexity, improving features or training appropriately."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Model Evaluation",
        "question": "Explain the difference between precision and recall.",
        "expected_answer": "Precision measures the proportion of predicted positive cases that are actually positive. Recall measures the proportion of actual positive cases correctly identified by the model."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Feature Engineering",
        "question": "What is feature engineering, and why is it important?",
        "expected_answer": "Feature engineering is the process of creating, transforming or selecting input variables to improve model performance. Good features help models identify useful patterns."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Cross Validation",
        "question": "What is K-Fold Cross Validation?",
        "expected_answer": "K-Fold Cross Validation divides data into K subsets. The model is trained K times, using one subset for validation and the remaining subsets for training in each iteration."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Gradient Descent",
        "question": "What is Gradient Descent in Machine Learning?",
        "expected_answer": "Gradient Descent is an optimization algorithm that updates model parameters in the direction that reduces the loss function, using gradients and a learning rate."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Data Preprocessing",
        "question": "How would you handle missing values in a dataset?",
        "expected_answer": "Missing values can be handled by removing affected rows or columns when appropriate, or imputing values using mean, median, mode or more advanced methods depending on the data and missingness pattern."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Regularization",
        "question": "What is the difference between L1 and L2 regularization?",
        "expected_answer": "L1 regularization adds the absolute values of coefficients to the loss and can produce sparse models. L2 regularization adds squared coefficients and generally shrinks weights toward zero."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Decision Trees",
        "question": "How does a Decision Tree make predictions?",
        "expected_answer": "A Decision Tree repeatedly splits data using feature-based conditions. A prediction is made by following the decision path from the root node to a leaf node."
    },
    {
        "category": "Technical",
        "difficulty": "Medium",
        "topic": "Ensemble Learning",
        "question": "What is the difference between Bagging and Boosting?",
        "expected_answer": "Bagging trains multiple models independently, often on different bootstrap samples, and combines their predictions. Boosting trains models sequentially, with later models focusing on errors made by earlier models."
    },

    # ==================================================
    # TECHNICAL - HARD (10)
    # ==================================================

    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Bias Variance Tradeoff",
        "question": "Explain the bias-variance tradeoff and its impact on model generalization.",
        "expected_answer": "Bias represents errors from overly simple assumptions, while variance represents sensitivity to training data. Increasing model complexity may reduce bias but increase variance. Good generalization requires balancing both."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Imbalanced Datasets",
        "question": "How would you evaluate a classification model on a highly imbalanced dataset?",
        "expected_answer": "I would avoid relying only on accuracy and examine precision, recall, F1-score, PR-AUC and the confusion matrix. I would also consider class weighting, resampling and threshold tuning using training or validation data."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Data Leakage",
        "question": "What is data leakage, and how can it affect model performance?",
        "expected_answer": "Data leakage occurs when information unavailable at prediction time enters model training. It produces misleadingly high evaluation scores and poor real-world performance. Proper splitting and preprocessing pipelines help prevent it."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Hyperparameter Tuning",
        "question": "Explain Grid Search and Random Search for hyperparameter optimization.",
        "expected_answer": "Grid Search evaluates every specified combination of hyperparameters. Random Search samples combinations from defined distributions and can explore large search spaces more efficiently when only some parameters strongly influence performance."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Gradient Optimization",
        "question": "How do learning rate and batch size affect neural network training?",
        "expected_answer": "Learning rate controls the size of parameter updates. A rate that is too high may cause unstable training, while one that is too low can slow convergence. Batch size affects gradient estimates, memory usage and training dynamics."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Principal Component Analysis",
        "question": "Explain how Principal Component Analysis reduces dimensionality.",
        "expected_answer": "PCA transforms correlated features into orthogonal principal components ordered by explained variance. Keeping the leading components reduces dimensionality while preserving as much variance as possible."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Concept Drift",
        "question": "What is concept drift, and how would you detect it in a deployed ML system?",
        "expected_answer": "Concept drift occurs when the relationship between input features and target outcomes changes over time. It can be detected by monitoring prediction performance, data distributions and model errors, followed by investigation and retraining when appropriate."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Model Deployment",
        "question": "What factors would you consider when deploying a Machine Learning model into production?",
        "expected_answer": "I would consider latency, scalability, reproducibility, preprocessing consistency, monitoring, model versioning, security, resource usage, reliability and a rollback strategy."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Explainable AI",
        "question": "Why is Explainable AI important, and name two techniques used for model interpretation.",
        "expected_answer": "Explainable AI helps users understand model predictions, identify potential bias and improve trust. SHAP and LIME are commonly used techniques for interpreting model behavior."
    },
    {
        "category": "Technical",
        "difficulty": "Hard",
        "topic": "Neural Network Optimization",
        "question": "What is the vanishing gradient problem, and how can it be addressed?",
        "expected_answer": "The vanishing gradient problem occurs when gradients become extremely small during backpropagation, making early layers learn very slowly. ReLU-like activations, suitable initialization, residual connections and architectures such as LSTMs can help address it."
    },

    # ==================================================
    # HR - EASY (5)
    # ==================================================

    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Introduction",
        "question": "Tell me about yourself.",
        "expected_answer": "A good response briefly covers educational background, relevant technical skills, projects, interests and career goals, focusing on information relevant to the AI/ML internship."
    },
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Motivation",
        "question": "Why do you want to work as an AI/ML intern?",
        "expected_answer": "A strong answer explains genuine interest in AI and Machine Learning, willingness to apply theoretical knowledge, learn from experienced professionals and contribute to practical projects."
    },
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Strengths",
        "question": "What are your biggest strengths?",
        "expected_answer": "The candidate should mention relevant strengths such as problem-solving, analytical thinking, curiosity or teamwork and support them with a genuine example."
    },
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Career Goals",
        "question": "Where do you see yourself in the next three years?",
        "expected_answer": "A suitable response describes a realistic goal of developing strong technical skills, gaining practical experience and growing into a capable AI/ML professional."
    },
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Company Interest",
        "question": "Why should we select you for this internship?",
        "expected_answer": "The candidate should connect relevant skills, project experience, learning ability, problem-solving and enthusiasm with the internship requirements."
    },

    # ==================================================
    # HR - MEDIUM (5)
    # ==================================================

    {
        "category": "HR",
        "difficulty": "Medium",
        "topic": "Problem Solving",
        "question": "Describe a challenging technical problem you faced and how you solved it.",
        "expected_answer": "A strong response explains the situation, the specific challenge, the steps taken to investigate and solve it, and the final outcome. A real project example is preferred."
    },
    {
        "category": "HR",
        "difficulty": "Medium",
        "topic": "Teamwork",
        "question": "How would you handle a disagreement with a teammate during a project?",
        "expected_answer": "I would listen to the teammate's perspective, discuss the technical facts, compare possible solutions and work toward a decision that supports the project goals."
    },
    {
        "category": "HR",
        "difficulty": "Medium",
        "topic": "Time Management",
        "question": "How do you manage multiple tasks with approaching deadlines?",
        "expected_answer": "I prioritize tasks based on urgency and impact, break larger tasks into smaller steps, track progress and communicate early if a deadline is at risk."
    },
    {
        "category": "HR",
        "difficulty": "Medium",
        "topic": "Learning Ability",
        "question": "Tell me about a technical skill you learned independently.",
        "expected_answer": "A strong answer identifies the skill, explains the learning resources and practice method, and gives an example of how the skill was applied."
    },
    {
        "category": "HR",
        "difficulty": "Medium",
        "topic": "Receiving Feedback",
        "question": "How do you respond when someone criticizes your work?",
        "expected_answer": "I listen carefully, clarify the feedback, evaluate it objectively and make improvements. Constructive criticism is an opportunity to improve my work."
    },

    # ==================================================
    # HR - HARD (5)
    # ==================================================

    {
        "category": "HR",
        "difficulty": "Hard",
        "topic": "Failure and Resilience",
        "question": "Describe a failure that taught you an important professional lesson.",
        "expected_answer": "The candidate should describe a genuine failure, take responsibility where appropriate, explain what was learned and demonstrate how subsequent behavior or results improved."
    },
    {
        "category": "HR",
        "difficulty": "Hard",
        "topic": "Ethical Decision Making",
        "question": "What would you do if you discovered that your team's ML model produces biased predictions?",
        "expected_answer": "I would investigate the issue, document evidence, examine affected groups and data sources, communicate the risk to the team and support corrective testing before the model is used."
    },
    {
        "category": "HR",
        "difficulty": "Hard",
        "topic": "Ownership",
        "question": "What would you do if you were assigned a task involving a technology you had never used before?",
        "expected_answer": "I would clarify the expected outcome, identify the knowledge gaps, learn the essential concepts, build a small prototype, seek guidance when necessary and communicate progress."
    },
    {
        "category": "HR",
        "difficulty": "Hard",
        "topic": "Handling Pressure",
        "question": "How would you handle an important project deadline if your model was still producing inconsistent results?",
        "expected_answer": "I would communicate the situation early, investigate the main causes, prioritize essential fixes, validate results honestly and avoid presenting unreliable model performance as successful."
    },
    {
        "category": "HR",
        "difficulty": "Hard",
        "topic": "Career Commitment",
        "question": "Why should we invest time in mentoring you instead of selecting a more experienced candidate?",
        "expected_answer": "I would highlight my learning ability, foundational knowledge, curiosity, accountability and willingness to apply feedback. I would also explain how I can contribute while developing under mentorship."
    },

    # ==================================================
    # APTITUDE - EASY (5)
    # ==================================================

    {
        "category": "Aptitude",
        "difficulty": "Easy",
        "topic": "Percentage",
        "question": "What is 20% of 250?",
        "expected_answer": "50. Calculation: 250 multiplied by 20 divided by 100 equals 50."
    },
    {
        "category": "Aptitude",
        "difficulty": "Easy",
        "topic": "Number Series",
        "question": "Find the next number: 2, 4, 8, 16, 32, ?",
        "expected_answer": "64. Each number is multiplied by 2."
    },
    {
        "category": "Aptitude",
        "difficulty": "Easy",
        "topic": "Average",
        "question": "Find the average of 10, 20, 30, 40 and 50.",
        "expected_answer": "30. The sum is 150, and 150 divided by 5 equals 30."
    },
    {
        "category": "Aptitude",
        "difficulty": "Easy",
        "topic": "Ratio",
        "question": "If the ratio of two numbers is 2:3 and the first number is 10, what is the second number?",
        "expected_answer": "15. The scale factor is 10 divided by 2, which is 5. Therefore, the second number is 3 multiplied by 5."
    },
    {
        "category": "Aptitude",
        "difficulty": "Easy",
        "topic": "Time and Work",
        "question": "If a person completes a task in 10 days, what fraction of the task is completed in one day at a constant rate?",
        "expected_answer": "One-tenth of the task, or 10%, assuming a constant work rate."
    },

    # ==================================================
    # APTITUDE - MEDIUM (5)
    # ==================================================

    {
        "category": "Aptitude",
        "difficulty": "Medium",
        "topic": "Probability",
        "question": "A fair six-sided die is rolled once. What is the probability of getting an even number?",
        "expected_answer": "1/2 or 50%. The favorable outcomes are 2, 4 and 6 out of 6 equally likely outcomes."
    },
    {
        "category": "Aptitude",
        "difficulty": "Medium",
        "topic": "Time and Work",
        "question": "A can complete a task in 10 days and B can complete it in 15 days. How many days will they take working together?",
        "expected_answer": "6 days. Their combined daily work rate is 1/10 plus 1/15, which equals 1/6 of the task per day."
    },
    {
        "category": "Aptitude",
        "difficulty": "Medium",
        "topic": "Profit and Loss",
        "question": "An item costs 800 and is sold for 1,000. What is the profit percentage?",
        "expected_answer": "25%. Profit is 200, and profit percentage is 200 divided by 800 multiplied by 100."
    },
    {
        "category": "Aptitude",
        "difficulty": "Medium",
        "topic": "Number Series",
        "question": "Find the next number: 3, 8, 15, 24, 35, ?",
        "expected_answer": "48. The differences are 5, 7, 9 and 11. The next difference is 13, so 35 plus 13 equals 48."
    },
    {
        "category": "Aptitude",
        "difficulty": "Medium",
        "topic": "Logical Reasoning",
        "question": "All machine learning engineers know Python. Some Python programmers know SQL. Can we conclude that all machine learning engineers know SQL?",
        "expected_answer": "No. The statements do not establish that machine learning engineers belong to the group of Python programmers who know SQL."
    },

    # ==================================================
    # APTITUDE - HARD (5)
    # ==================================================

    {
        "category": "Aptitude",
        "difficulty": "Hard",
        "topic": "Probability",
        "question": "A bag contains 4 red balls and 6 blue balls. Two balls are selected without replacement. What is the probability that both are red?",
        "expected_answer": "2/15. The probability is 4/10 multiplied by 3/9, which equals 12/90 or 2/15."
    },
    {
        "category": "Aptitude",
        "difficulty": "Hard",
        "topic": "Combinations",
        "question": "How many different ways can 3 students be selected from a group of 8 students?",
        "expected_answer": "56. The number of combinations is 8 choose 3, calculated as 8 factorial divided by 3 factorial multiplied by 5 factorial."
    },
    {
        "category": "Aptitude",
        "difficulty": "Hard",
        "topic": "Permutations",
        "question": "How many distinct arrangements can be formed using all the letters of the word DATA?",
        "expected_answer": "12. There are 4 letters with A repeated twice, so the number of distinct arrangements is 4 factorial divided by 2 factorial, which equals 12."
    },
    {
        "category": "Aptitude",
        "difficulty": "Hard",
        "topic": "Probability",
        "question": "Two fair coins are tossed. Given that at least one coin shows heads, what is the probability that both coins show heads?",
        "expected_answer": "1/3. The possible outcomes given at least one head are HH, HT and TH. Only HH has two heads."
    },
    {
        "category": "Aptitude",
        "difficulty": "Hard",
        "topic": "Data Interpretation",
        "question": "A dataset contains 500 records. If 12% are missing values and 20% of the remaining records are duplicates, how many records remain after removing both?",
        "expected_answer": "352 records. Missing records are 60, leaving 440. Removing 20% of 440, which is 88, leaves 352 records."
    },
]

DATA_SCIENCE_INTERN_QUESTIONS = [
    # TECHNICAL - EASY (10)
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Science", "question": "What is Data Science?", "expected_answer": "Data Science is the field of extracting useful insights from data using statistics, programming, and domain knowledge."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Python", "question": "Why is Python widely used in Data Science?", "expected_answer": "Python has simple syntax and powerful libraries such as Pandas, NumPy, Matplotlib, and Scikit-learn."},
    {"category": "Technical", "difficulty": "Easy", "topic": "NumPy", "question": "What is NumPy used for?", "expected_answer": "NumPy provides efficient arrays and mathematical operations for numerical computing."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Pandas", "question": "What is a Pandas DataFrame?", "expected_answer": "A DataFrame is a two-dimensional labeled data structure with rows and columns."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Cleaning", "question": "What are missing values in a dataset?", "expected_answer": "Missing values are data entries that are absent or recorded as null or NaN."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Statistics", "question": "What is the mean of a dataset?", "expected_answer": "The mean is the sum of all observations divided by the number of observations."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Statistics", "question": "What is the difference between mean and median?", "expected_answer": "Mean is the arithmetic average, while median is the middle value after sorting the data."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Visualization", "question": "Why do data scientists use charts and graphs?", "expected_answer": "They help identify patterns, trends, distributions, and relationships in data."},
    {"category": "Technical", "difficulty": "Easy", "topic": "SQL", "question": "What is the purpose of the SQL SELECT statement?", "expected_answer": "SELECT retrieves specified columns or expressions from a database table."},
    {
        "category": "Technical",
        "difficulty": "Easy",
        "topic": "Data Science Workflow",
        "question": "What are the main steps involved in a typical data science project?",
        "expected_answer": "A typical data science project includes defining the problem, collecting data, cleaning and exploring data, preparing features, building and evaluating models, and communicating results."
    },

    # TECHNICAL - MEDIUM (10)
    {"category": "Technical", "difficulty": "Medium", "topic": "Data Cleaning", "question": "How would you handle missing values in a numerical column?", "expected_answer": "I would inspect the missingness pattern and may use deletion, mean or median imputation, or a model-based method depending on the data and context."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Pandas", "question": "What is the difference between merge() and concat() in Pandas?", "expected_answer": "merge combines DataFrames using common keys, while concat joins DataFrames along an axis."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Statistics", "question": "What does standard deviation tell us?", "expected_answer": "It measures how spread out observations are around the mean."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Statistics", "question": "What is correlation, and does it imply causation?", "expected_answer": "Correlation measures association between variables. It does not by itself establish that one variable causes the other."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Data Visualization", "question": "When would you use a box plot?", "expected_answer": "A box plot summarizes a distribution using quartiles and median and helps identify potential outliers."},
    {"category": "Technical", "difficulty": "Medium", "topic": "SQL", "question": "What is the difference between INNER JOIN and LEFT JOIN?", "expected_answer": "INNER JOIN returns matching rows from both tables, while LEFT JOIN retains all left-table rows and matching right-table data."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Machine Learning", "question": "What is the difference between classification and regression?", "expected_answer": "Classification predicts discrete classes, while regression predicts continuous numerical values."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Machine Learning", "question": "What is overfitting in machine learning?", "expected_answer": "Overfitting occurs when a model learns training data too closely, including noise, and performs poorly on unseen data."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Model Evaluation", "question": "What is the purpose of splitting data into training and testing sets?", "expected_answer": "Training data fits the model, while testing data estimates how well it generalizes to unseen examples."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Feature Engineering", "question": "What is feature scaling, and why is it useful?", "expected_answer": "Feature scaling puts numerical features on comparable scales and can improve algorithms sensitive to feature magnitude."},

    # TECHNICAL - HARD (10)
    {"category": "Technical", "difficulty": "Hard", "topic": "Statistics", "question": "Explain the Central Limit Theorem and its importance in data analysis.", "expected_answer": "Under suitable conditions, the sampling distribution of the sample mean approaches a normal distribution as sample size increases. This supports statistical inference."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Statistics", "question": "What is the difference between a confidence interval and a prediction interval?", "expected_answer": "A confidence interval estimates uncertainty around a population parameter or mean response, while a prediction interval estimates a range for an individual future observation and is generally wider."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Hypothesis Testing", "question": "What is a p-value, and how should it be interpreted?", "expected_answer": "A p-value is the probability, assuming the null hypothesis is true, of observing results at least as extreme as those obtained. It is not the probability that the null hypothesis is true."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Machine Learning", "question": "Explain the bias-variance trade-off.", "expected_answer": "High bias causes underfitting and high variance causes sensitivity to training data. Model complexity and validation help balance the two."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Model Evaluation", "question": "Why can accuracy be misleading on an imbalanced dataset?", "expected_answer": "A model can achieve high accuracy by predicting the majority class while failing on the minority class. Precision, recall, F1-score, and PR-AUC may be more informative."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Model Evaluation", "question": "Explain precision and recall, and describe when recall is especially important.", "expected_answer": "Precision is the fraction of predicted positives that are correct; recall is the fraction of actual positives detected. Recall is especially important when missing positive cases is costly."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Machine Learning", "question": "What is data leakage, and how can you prevent it?", "expected_answer": "Data leakage occurs when training uses information unavailable at prediction time. Split data before fitting preprocessing steps and keep target-derived or future information out of features."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Machine Learning", "question": "What is cross-validation, and why is it useful?", "expected_answer": "Cross-validation evaluates a model across multiple training and validation splits, providing a more stable estimate of generalization and helping with model selection."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Feature Engineering", "question": "How would you handle a categorical feature with thousands of unique values?", "expected_answer": "I would assess its meaning and frequency, then consider grouping rare categories, feature hashing, carefully validated target encoding, or models that handle categorical features."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Machine Learning", "question": "How would you investigate a machine learning model whose performance drops after deployment?", "expected_answer": "I would check data quality, schema changes, training-serving skew, data and concept drift, label delays, and metric changes, then compare recent data with training data and validate a corrective model."},

    # HR - EASY (5)
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Data Science Motivation",
        "question": "Why are you interested in starting your career in data science?",
        "expected_answer": "A suitable response explains an interest in discovering patterns, solving real-world problems using data, learning analytical techniques, and developing practical data science skills."
    },
    {"category": "HR", "difficulty": "Easy", "topic": "Motivation", "question": "Why do you want to become a Data Scientist?", "expected_answer": "The candidate should describe an interest in working with data, solving problems, discovering insights, and supporting decisions."},
    {"category": "HR", "difficulty": "Easy", "topic": "Company Interest", "question": "Why are you interested in this internship?", "expected_answer": "The candidate should connect the internship to practical learning, relevant skills, mentorship, and career development."},
    {"category": "HR", "difficulty": "Easy", "topic": "Strengths", "question": "What are your strongest qualities?", "expected_answer": "The candidate should mention relevant strengths such as analytical thinking, curiosity, communication, or problem-solving with examples."},
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Data Science Career Interests",
        "question": "What motivates you to work with real-world datasets?",
        "expected_answer": "A suitable response explains an interest in exploring practical problems, finding meaningful patterns, validating insights, and using evidence to support decisions."
    },

    # HR - MEDIUM (5)
    {"category": "HR", "difficulty": "Medium", "topic": "Teamwork", "question": "Describe a time you worked with a team to solve a problem.", "expected_answer": "The candidate should explain the situation, their responsibility, collaboration, actions, and outcome using a specific example."},
    {"category": "HR", "difficulty": "Medium", "topic": "Problem Solving", "question": "Tell me about a challenging problem you faced in a project and how you solved it.", "expected_answer": "The candidate should describe the challenge, analysis, possible solutions, chosen approach, and measurable result."},
    {"category": "HR", "difficulty": "Medium", "topic": "Time Management", "question": "How do you manage multiple deadlines?", "expected_answer": "The candidate should explain how they prioritize tasks, break work into milestones, track progress, and communicate delays."},
    {"category": "HR", "difficulty": "Medium", "topic": "Learning", "question": "How do you keep your data science knowledge up to date?", "expected_answer": "The candidate may mention documentation, courses, technical articles, practice projects, communities, and experimentation."},
    {"category": "HR", "difficulty": "Medium", "topic": "Feedback", "question": "How do you respond when someone critiques your analysis or project?", "expected_answer": "The candidate should listen openly, clarify feedback, verify the issue, make improvements, and explain decisions professionally."},

    # HR - HARD (5)
    {"category": "HR", "difficulty": "Hard", "topic": "Ethics", "question": "What would you do if a manager asked you to present data in a misleading way?", "expected_answer": "The candidate should explain the limitations and evidence honestly, suggest an accurate presentation, document concerns, and follow appropriate escalation channels if necessary."},
    {"category": "HR", "difficulty": "Hard", "topic": "Decision Making", "question": "Describe a situation where you had to make a decision with incomplete information.", "expected_answer": "The candidate should explain available evidence, assumptions, risks, decision criteria, actions, and how they handled uncertainty."},
    {"category": "HR", "difficulty": "Hard", "topic": "Conflict Resolution", "question": "How would you handle a disagreement with a teammate about the correct analytical approach?", "expected_answer": "The candidate should compare assumptions and evidence, agree on evaluation criteria, test approaches where possible, and communicate the decision respectfully."},
    {"category": "HR", "difficulty": "Hard", "topic": "Accountability", "question": "What would you do if you discovered a serious error in an analysis you had already shared?", "expected_answer": "The candidate should verify the error, promptly inform stakeholders, explain its impact, correct the analysis, and take steps to prevent recurrence."},
    {"category": "HR", "difficulty": "Hard", "topic": "Communication", "question": "How would you explain a complex statistical result to a non-technical stakeholder?", "expected_answer": "The candidate should use plain language, a relevant example or visualization, explain uncertainty and limitations, and focus on the business implication."},

    # APTITUDE - EASY (5)
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Percentage", "question": "A dataset contains 200 records. If 25% are incomplete, how many records are incomplete?", "expected_answer": "50 records."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Average", "question": "Find the average of 10, 20, 30, 40, and 50.", "expected_answer": "30."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Ratio", "question": "The ratio of two groups is 2:3 and their total size is 25. How many members are in the smaller group?", "expected_answer": "10 members."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Number Series", "question": "Find the next number: 3, 6, 9, 12, __.", "expected_answer": "15. The sequence increases by 3."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Probability", "question": "What is the probability of getting heads when a fair coin is tossed once?", "expected_answer": "1/2 or 0.5."},

    # APTITUDE - MEDIUM (5)
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Percentage", "question": "A model's accuracy improves from 80% to 90%. What is the relative percentage increase?", "expected_answer": "12.5%. The increase is 10 percentage points, which is 10/80 × 100 = 12.5% relative improvement."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Average", "question": "The average of 6 numbers is 15. If one number, 20, is removed, what is the average of the remaining numbers?", "expected_answer": "14. The original sum is 90; after removing 20, the sum is 70, and 70/5 = 14."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Probability", "question": "A bag contains 3 red and 2 blue balls. What is the probability of drawing a blue ball?", "expected_answer": "2/5 or 0.4."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Time and Work", "question": "A person completes a task in 6 days. What fraction of the task is completed in 2 days at the same rate?", "expected_answer": "1/3 of the task."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Data Interpretation", "question": "A company receives 500 applications. If 40% pass the first screening and 25% of those pass the next stage, how many pass the next stage?", "expected_answer": "50 applicants. 500 × 0.40 × 0.25 = 50."},

    # APTITUDE - HARD (5)
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Probability", "question": "Two fair dice are rolled. What is the probability that their sum is 8?", "expected_answer": "5/36. The favorable outcomes are (2,6), (3,5), (4,4), (5,3), and (6,2)."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Statistics", "question": "A dataset has mean 20 across 10 observations. If every observation is increased by 5, what is the new mean?", "expected_answer": "25. Adding a constant to every observation increases the mean by that constant."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Permutations", "question": "How many different arrangements can be made using all the letters of the word DATA?", "expected_answer": "12. There are 4 letters with A repeated twice, so 4!/2! = 12."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Percentage", "question": "A value increases by 20% and then decreases by 20%. What is the overall percentage change?", "expected_answer": "A 4% decrease. If the initial value is 100, it becomes 120 and then 96."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Data Interpretation", "question": "A dataset has 1,000 records. 30% are removed during cleaning, and 20% of the remaining records are removed as duplicates. How many records remain?", "expected_answer": "560 records. After the first step 700 remain; removing 20% of 700 leaves 560."}
]

PYTHON_DEVELOPER_INTERN_QUESTIONS = [
    # TECHNICAL - EASY (10)
    {"category": "Technical", "difficulty": "Easy", "topic": "Python Basics", "question": "What is Python, and why is it popular?", "expected_answer": "Python is a high-level, interpreted programming language known for readable syntax, a large ecosystem, and broad applications."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Types", "question": "Name some built-in data types in Python.", "expected_answer": "Common built-in types include int, float, str, bool, list, tuple, set, and dict."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Collections", "question": "What is the difference between a list and a tuple?", "expected_answer": "Lists are mutable, while tuples are immutable sequences."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Collections", "question": "What is a dictionary in Python?", "expected_answer": "A dictionary is a mutable mapping that stores key-value pairs."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Control Flow", "question": "What is the purpose of an if statement?", "expected_answer": "An if statement executes a block of code when its condition evaluates to true."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Functions", "question": "How do you define a function in Python?", "expected_answer": "Use the def keyword followed by the function name, parameters, and an indented body."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Loops", "question": "What is the difference between a for loop and a while loop?", "expected_answer": "A for loop iterates over an iterable, while a while loop repeats as long as its condition is true."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Strings", "question": "How can you convert a string to lowercase in Python?", "expected_answer": "Use the string lower() method."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Exception Handling", "question": "What is the purpose of try and except?", "expected_answer": "They handle exceptions so a program can respond to runtime errors without abruptly terminating."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Modules", "question": "What is a Python module?", "expected_answer": "A module is a Python file containing reusable definitions such as functions, classes, and variables."},

    # TECHNICAL - MEDIUM (10)
    {"category": "Technical", "difficulty": "Medium", "topic": "Functions", "question": "What is the difference between parameters and arguments?", "expected_answer": "Parameters are names in a function definition; arguments are the actual values supplied when calling the function."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Functions", "question": "What are *args and **kwargs used for?", "expected_answer": "*args collects extra positional arguments into a tuple, while **kwargs collects extra keyword arguments into a dictionary."},
    {"category": "Technical", "difficulty": "Medium", "topic": "OOP", "question": "What is the difference between a class and an object?", "expected_answer": "A class defines a type and its behavior, while an object is an instance of that class."},
    {"category": "Technical", "difficulty": "Medium", "topic": "OOP", "question": "What is inheritance in Python?", "expected_answer": "Inheritance allows a class to derive and reuse attributes and methods from another class."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Comprehensions", "question": "What is a list comprehension?", "expected_answer": "It is a concise way to create a list by evaluating an expression for items in an iterable, optionally with a condition."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Iterators", "question": "What is the difference between an iterable and an iterator?", "expected_answer": "An iterable can provide an iterator; an iterator produces values one at a time using next() and maintains iteration state."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Generators", "question": "What is a generator in Python?", "expected_answer": "A generator produces values lazily, commonly using yield, instead of storing all results at once."},
    {"category": "Technical", "difficulty": "Medium", "topic": "File Handling", "question": "Why is the with statement useful when working with files?", "expected_answer": "It uses a context manager to ensure the file is properly closed, including when an exception occurs."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Exception Handling", "question": "What is the difference between raise and assert?", "expected_answer": "raise explicitly raises an exception; assert checks a debugging condition and raises AssertionError when it is false."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Virtual Environments", "question": "Why should Python projects use virtual environments?", "expected_answer": "They isolate project dependencies and versions, reducing conflicts between projects."},

    # TECHNICAL - HARD (10)
    {"category": "Technical", "difficulty": "Hard", "topic": "Memory Management", "question": "How does Python manage memory?", "expected_answer": "Python manages objects in a private memory area, uses reference counting and cyclic garbage collection in CPython, and provides automatic memory management."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Decorators", "question": "What is a decorator, and how does it work?", "expected_answer": "A decorator is a callable that takes another callable and returns a modified or wrapped callable, commonly using the @ syntax."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Concurrency", "question": "What is the Global Interpreter Lock in CPython?", "expected_answer": "The GIL in standard CPython allows only one thread at a time to execute Python bytecode in a process, affecting CPU-bound threading; behavior can vary by Python build and version."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Concurrency", "question": "When would you choose multiprocessing instead of multithreading?", "expected_answer": "Multiprocessing is useful for CPU-bound work because separate processes can execute in parallel, while threads are often useful for I/O-bound tasks."},
    {"category": "Technical", "difficulty": "Hard", "topic": "OOP", "question": "What is method resolution order in Python?", "expected_answer": "Method resolution order defines the order in which Python searches base classes for attributes and methods, especially with multiple inheritance."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Data Model", "question": "What is the difference between __str__ and __repr__?", "expected_answer": "__str__ provides a user-friendly string representation; __repr__ aims to provide an unambiguous developer-oriented representation."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Python Internals", "question": "What is the difference between shallow copy and deep copy?", "expected_answer": "A shallow copy creates a new outer object but shares nested objects; a deep copy recursively copies nested objects where supported."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Testing", "question": "How would you write unit tests for a Python function?", "expected_answer": "Use a testing framework such as unittest or pytest, prepare inputs and expected outputs, test edge cases, and isolate dependencies when needed."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Performance", "question": "How would you investigate a slow Python application?", "expected_answer": "Profile the application, identify bottlenecks, inspect algorithmic complexity and I/O, benchmark changes, and optimize only measured hotspots."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Packaging", "question": "What is the purpose of __init__.py in a Python package?", "expected_answer": "__init__.py can mark a directory as a regular package and execute package initialization code; namespace packages can work without it."},

    # HR - EASY (5)
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Python Development Motivation",
        "question": "What interests you most about building applications with Python?",
        "expected_answer": "A suitable response highlights Python's readability, versatility, problem-solving opportunities, and interest in developing practical applications through programming."
    },
    {"category": "HR", "difficulty": "Easy", "topic": "Motivation", "question": "Why did you choose Python development?", "expected_answer": "The candidate should explain their interest in programming, problem-solving, automation, or building applications with Python."},
    {"category": "HR", "difficulty": "Easy", "topic": "Projects", "question": "Which Python project are you most proud of?", "expected_answer": "The candidate should describe a real project, their contribution, technologies used, challenges, and outcomes."},
    {"category": "HR", "difficulty": "Easy", "topic": "Strengths", "question": "What are your strengths as a developer?", "expected_answer": "The candidate should mention relevant strengths such as logical thinking, debugging, adaptability, or teamwork with examples."},
    {"category": "HR", "difficulty": "Easy", "topic": "Career Goals", "question": "What do you hope to learn during this internship?", "expected_answer": "The candidate should mention practical coding, software development practices, collaboration, testing, and feedback."},

    # HR - MEDIUM (5)
    {"category": "HR", "difficulty": "Medium", "topic": "Debugging", "question": "Describe a difficult programming bug you solved.", "expected_answer": "The candidate should explain the issue, debugging approach, root cause, solution, and lesson learned."},
    {"category": "HR", "difficulty": "Medium", "topic": "Teamwork", "question": "How do you handle disagreements during code reviews?", "expected_answer": "The candidate should discuss evidence, coding standards, respectful communication, and willingness to improve the code."},
    {"category": "HR", "difficulty": "Medium", "topic": "Time Management", "question": "How do you prioritize tasks when several features are due?", "expected_answer": "The candidate should consider impact, urgency, dependencies, effort, and communicate progress or risks."},
    {"category": "HR", "difficulty": "Medium", "topic": "Learning", "question": "How do you learn an unfamiliar Python library?", "expected_answer": "The candidate should mention official documentation, small experiments, examples, and applying the library to a practical task."},
    {"category": "HR", "difficulty": "Medium", "topic": "Ownership", "question": "What would you do if you could not complete an assigned task on time?", "expected_answer": "The candidate should communicate early, explain blockers, provide a realistic update, and seek help or reprioritization."},

    # HR - HARD (5)
    {"category": "HR", "difficulty": "Hard", "topic": "Accountability", "question": "What would you do if your code caused a production issue?", "expected_answer": "The candidate should report it promptly, help contain the impact, investigate the root cause, support a fix, and add preventive tests or monitoring."},
    {"category": "HR", "difficulty": "Hard", "topic": "Ethics", "question": "What would you do if a teammate asked you to hide a known software defect?", "expected_answer": "The candidate should explain the risk honestly, document the defect, communicate through appropriate channels, and prioritize user safety and reliability."},
    {"category": "HR", "difficulty": "Hard", "topic": "Decision Making", "question": "How would you decide between delivering quickly and improving code quality?", "expected_answer": "The candidate should assess risk and impact, preserve essential quality and tests, communicate trade-offs, and plan follow-up improvements."},
    {"category": "HR", "difficulty": "Hard", "topic": "Conflict Resolution", "question": "How would you respond if a senior developer strongly rejected your proposed solution?", "expected_answer": "The candidate should ask for reasoning, compare alternatives against requirements, accept valid feedback, and respectfully support an evidence-based decision."},
    {"category": "HR", "difficulty": "Hard", "topic": "Adaptability", "question": "What would you do if project requirements changed shortly before a deadline?", "expected_answer": "The candidate should clarify the new requirements, assess scope and impact, communicate trade-offs, reprioritize, and agree on a realistic delivery plan."},

    # APTITUDE - EASY (5)
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Arithmetic", "question": "What is 15% of 200?", "expected_answer": "30."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Average", "question": "Find the average of 12, 18, and 24.", "expected_answer": "18."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Number Series", "question": "Find the next number: 2, 4, 8, 16, __.", "expected_answer": "32. Each term is multiplied by 2."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Ratio", "question": "A team has 4 developers and 6 testers. What is the ratio of developers to testers in simplest form?", "expected_answer": "2:3."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Time", "question": "How many minutes are there in 2.5 hours?", "expected_answer": "150 minutes."},

    # APTITUDE - MEDIUM (5)
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Work and Time", "question": "A developer completes a task in 8 hours. At the same rate, what fraction is completed in 3 hours?", "expected_answer": "3/8 of the task."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Percentage", "question": "A software tool costs 800 units and receives a 15% discount. What is the discounted cost?", "expected_answer": "680 units."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Probability", "question": "A fair die is rolled once. What is the probability of getting an even number?", "expected_answer": "1/2 or 0.5."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Average", "question": "The average of 5 numbers is 20. If four numbers total 72, what is the fifth number?", "expected_answer": "28. The total is 100, so 100 - 72 = 28."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Data Interpretation", "question": "A team fixes 18 bugs in 3 days at a constant rate. How many bugs can it fix in 7 days?", "expected_answer": "42 bugs."},

    # APTITUDE - HARD (5)
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Probability", "question": "Two fair coins are tossed. What is the probability of getting exactly one head?", "expected_answer": "1/2. The favorable outcomes are HT and TH out of four equally likely outcomes."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Permutations", "question": "How many different arrangements can be made from the letters A, B, and C?", "expected_answer": "6. There are 3! = 6 arrangements."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Percentage", "question": "A value increases from 80 to 100. What is the percentage increase?", "expected_answer": "25%. The increase is 20/80 × 100 = 25%."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Work and Time", "question": "Worker A completes a task in 6 days and worker B in 3 days. How long will they take together at constant rates?", "expected_answer": "2 days. Their combined rate is 1/6 + 1/3 = 1/2 task per day."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Number Series", "question": "Find the next number: 1, 4, 9, 16, 25, __.", "expected_answer": "36. These are consecutive square numbers."}
]

DATA_ANALYST_INTERN_QUESTIONS = [
    # TECHNICAL - EASY (10)
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Analytics", "question": "What is data analytics?", "expected_answer": "Data analytics is the process of examining data to identify patterns, answer questions, and support decisions."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Excel", "question": "What is the purpose of a spreadsheet in data analysis?", "expected_answer": "A spreadsheet organizes data in rows and columns and supports calculations, filtering, sorting, and basic analysis."},
    {"category": "Technical", "difficulty": "Easy", "topic": "SQL", "question": "What is a database table?", "expected_answer": "A database table stores related data in rows and columns."},
    {"category": "Technical", "difficulty": "Easy", "topic": "SQL", "question": "What does the WHERE clause do in SQL?", "expected_answer": "WHERE filters rows according to a specified condition."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Statistics", "question": "What is the median?", "expected_answer": "The median is the middle value in sorted data, or the average of the two middle values when there is an even number of observations."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Visualization", "question": "What is a bar chart commonly used for?", "expected_answer": "A bar chart compares values across discrete categories."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Cleaning", "question": "What is a duplicate record?", "expected_answer": "A duplicate record is a repeated entry that represents the same entity or event according to the dataset's definition."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Excel", "question": "What does the SUM function do in Excel?", "expected_answer": "SUM adds the numerical values in specified cells or ranges."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Data Visualization", "question": "What is a dashboard?", "expected_answer": "A dashboard presents important metrics and visual summaries in one place to support monitoring and decisions."},
    {"category": "Technical", "difficulty": "Easy", "topic": "Python", "question": "Which Python library is commonly used for tabular data analysis?", "expected_answer": "Pandas is commonly used to load, clean, transform, and analyze tabular data."},

    # TECHNICAL - MEDIUM (10)
    {"category": "Technical", "difficulty": "Medium", "topic": "SQL", "question": "What is the difference between WHERE and HAVING in SQL?", "expected_answer": "WHERE filters rows before grouping, while HAVING filters groups after GROUP BY."},
    {"category": "Technical", "difficulty": "Medium", "topic": "SQL", "question": "What is the purpose of GROUP BY?", "expected_answer": "GROUP BY groups rows with matching values so aggregate calculations can be performed for each group."},
    {"category": "Technical", "difficulty": "Medium", "topic": "SQL", "question": "What is the difference between COUNT(*) and COUNT(column_name)?", "expected_answer": "COUNT(*) counts rows, while COUNT(column_name) counts non-NULL values in that column."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Excel", "question": "What is a PivotTable used for?", "expected_answer": "A PivotTable summarizes and reorganizes data to calculate aggregates and explore patterns by categories."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Statistics", "question": "What is the difference between correlation and covariance?", "expected_answer": "Both describe how two variables vary together. Covariance depends on their units, while correlation is standardized and ranges from -1 to +1."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Data Cleaning", "question": "How would you identify and handle outliers in a dataset?", "expected_answer": "Use visualizations and statistical methods such as IQR or z-scores to investigate outliers, then decide whether to retain, correct, transform, or exclude them based on context."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Data Visualization", "question": "When would you choose a line chart instead of a bar chart?", "expected_answer": "A line chart is useful for showing trends or changes across an ordered sequence, especially time."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Python", "question": "How do you select rows in Pandas where a column value is greater than 100?", "expected_answer": "Use boolean filtering such as df[df['column'] > 100]."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Data Quality", "question": "What is data validation, and why is it important?", "expected_answer": "Data validation checks whether values satisfy expected rules, formats, ranges, and constraints to improve data reliability."},
    {"category": "Technical", "difficulty": "Medium", "topic": "Business Intelligence", "question": "What is a KPI, and how is it different from a general metric?", "expected_answer": "A KPI is a measurable indicator tied to an important objective, while a metric is any quantitative measurement."},

    # TECHNICAL - HARD (10)
    {"category": "Technical", "difficulty": "Hard", "topic": "SQL", "question": "How would you find the second-highest distinct salary in an employee table?", "expected_answer": "One approach is to select the maximum salary below the overall maximum, using a subquery or a ranking function such as DENSE_RANK."},
    {"category": "Technical", "difficulty": "Hard", "topic": "SQL", "question": "What are window functions in SQL, and when would you use them?", "expected_answer": "Window functions calculate values across related rows without collapsing them into one row per group. They are useful for ranking, running totals, and comparisons with previous rows."},
    {"category": "Technical", "difficulty": "Hard", "topic": "SQL", "question": "How would you identify duplicate customer records using SQL?", "expected_answer": "Group by the fields that define customer identity and use HAVING COUNT(*) > 1, or use a window function to mark repeated records."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Statistics", "question": "What is Simpson's paradox?", "expected_answer": "Simpson's paradox occurs when a trend observed in separate groups reverses or disappears when the groups are combined, often due to confounding or different group proportions."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Statistics", "question": "How would you determine whether a difference between two group averages is statistically significant?", "expected_answer": "Define hypotheses, examine assumptions and data structure, choose an appropriate statistical test, calculate a p-value and confidence interval, and interpret practical significance as well."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Data Quality", "question": "How would you investigate inconsistent results between two business reports?", "expected_answer": "Compare definitions, filters, date ranges, joins, aggregation logic, source freshness, and transformation steps, then trace discrepancies back to source records."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Data Visualization", "question": "How can a misleading chart affect business decisions?", "expected_answer": "Poor scales, missing context, distorted axes, or inappropriate chart types can exaggerate or hide patterns and lead stakeholders to incorrect conclusions."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Business Analysis", "question": "How would you investigate a sudden decline in monthly sales?", "expected_answer": "Validate the data, compare periods and segments, examine product, region, channel, pricing, seasonality, and operational changes, then test plausible explanations."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Data Modeling", "question": "What is the difference between a fact table and a dimension table in a data warehouse?", "expected_answer": "A fact table stores measurable business events at a defined grain, while dimension tables store descriptive attributes used to filter and group those facts."},
    {"category": "Technical", "difficulty": "Hard", "topic": "Data Interpretation", "question": "How would you distinguish a real business trend from random variation?", "expected_answer": "Examine longer time periods, uncertainty, sample size, seasonality, relevant segments, data quality, and supporting evidence before drawing conclusions."},

    # HR - EASY (5)
    {
        "category": "HR",
        "difficulty": "Easy",
        "topic": "Analytical Thinking",
        "question": "Can you describe how you approach solving a problem using data?",
        "expected_answer": "A suitable response explains understanding the problem, identifying relevant data, checking data quality, analyzing patterns, and communicating findings clearly."
    },
    {"category": "HR", "difficulty": "Easy", "topic": "Motivation", "question": "Why are you interested in data analytics?", "expected_answer": "The candidate should explain their interest in understanding data, identifying patterns, solving problems, and supporting decisions."},
    {"category": "HR", "difficulty": "Easy", "topic": "Tools", "question": "Which data analysis tools have you used?", "expected_answer": "The candidate should mention tools they have genuinely used, such as Excel, SQL, Python, Pandas, or Power BI, with examples."},
    {"category": "HR", "difficulty": "Easy", "topic": "Projects", "question": "Describe one data analysis project you have completed.", "expected_answer": "The candidate should explain the objective, dataset, tools, analysis steps, findings, and personal contribution."},
    {"category": "HR", "difficulty": "Easy", "topic": "Career Goals", "question": "What do you want to achieve through this internship?", "expected_answer": "The candidate should describe practical learning goals, analytical experience, communication skills, and professional growth."},

    # HR - MEDIUM (5)
    {"category": "HR", "difficulty": "Medium", "topic": "Communication", "question": "How would you explain an unexpected data finding to a non-technical manager?", "expected_answer": "The candidate should explain the finding in plain language, provide relevant evidence and context, describe limitations, and discuss its business impact."},
    {"category": "HR", "difficulty": "Medium", "topic": "Problem Solving", "question": "Tell me about a time you found an error in a dataset.", "expected_answer": "The candidate should describe how they detected the issue, verified it, corrected or reported it, and prevented similar errors."},
    {"category": "HR", "difficulty": "Medium", "topic": "Teamwork", "question": "How would you collaborate with a business team that has unclear reporting requirements?", "expected_answer": "The candidate should ask clarifying questions, identify the decision to support, agree on metric definitions, and confirm requirements with stakeholders."},
    {"category": "HR", "difficulty": "Medium", "topic": "Time Management", "question": "How do you prioritize multiple data analysis requests?", "expected_answer": "The candidate should consider business impact, urgency, effort, dependencies, and communicate realistic timelines."},
    {"category": "HR", "difficulty": "Medium", "topic": "Feedback", "question": "What would you do if stakeholders disagreed with your analytical conclusion?", "expected_answer": "The candidate should review assumptions, present supporting evidence, listen to alternative context, and revise the analysis if new evidence justifies it."},

    # HR - HARD (5)
    {"category": "HR", "difficulty": "Hard", "topic": "Ethics", "question": "What would you do if someone asked you to remove valid data points to make a report look better?", "expected_answer": "The candidate should refuse to manipulate results, explain the analytical consequences, document the request, and use appropriate escalation channels if needed."},
    {"category": "HR", "difficulty": "Hard", "topic": "Privacy", "question": "How would you handle a dataset containing confidential customer information?", "expected_answer": "The candidate should follow access policies, use only necessary data, apply approved safeguards and anonymization where appropriate, and avoid unauthorized sharing."},
    {"category": "HR", "difficulty": "Hard", "topic": "Decision Making", "question": "How would you respond if a business leader demanded a conclusion that the available data could not support?", "expected_answer": "The candidate should communicate the evidence limits, distinguish facts from assumptions, explain what additional data is needed, and offer a defensible alternative analysis."},
    {"category": "HR", "difficulty": "Hard", "topic": "Accountability", "question": "What would you do if you discovered that a dashboard you published contained an incorrect KPI?", "expected_answer": "The candidate should verify the issue, notify affected users, correct the calculation, assess the impact, and add validation checks to prevent recurrence."},
    {"category": "HR", "difficulty": "Hard", "topic": "Conflict Resolution", "question": "How would you handle a disagreement about the definition of an important business metric?", "expected_answer": "The candidate should identify the business purpose, compare definitions and consequences, consult stakeholders, document an agreed definition, and apply it consistently."},

    # APTITUDE - EASY (5)
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Percentage", "question": "What is 20% of 350?", "expected_answer": "70."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Average", "question": "Find the average of 5, 10, 15, and 20.", "expected_answer": "12.5."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Ratio", "question": "The ratio of online to offline sales is 3:2. If total sales are 100, what are online sales?", "expected_answer": "60."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Number Series", "question": "Find the next number: 5, 10, 15, 20, __.", "expected_answer": "25."},
    {"category": "Aptitude", "difficulty": "Easy", "topic": "Percentage", "question": "A report contains 80 records, of which 10 are invalid. What percentage is valid?", "expected_answer": "87.5%."},

    # APTITUDE - MEDIUM (5)
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Percentage", "question": "Sales increase from 400 to 500 units. What is the percentage increase?", "expected_answer": "25%."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Average", "question": "The average of 8 values is 12. If a ninth value of 21 is added, what is the new average?", "expected_answer": "13. The original sum is 96; (96 + 21)/9 = 13."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Probability", "question": "A box contains 4 green and 6 yellow balls. What is the probability of randomly selecting a green ball?", "expected_answer": "4/10 = 2/5 = 0.4."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Data Interpretation", "question": "A store sells 120 products on Monday and 150 on Tuesday. What is the average daily sales across these two days?", "expected_answer": "135 products."},
    {"category": "Aptitude", "difficulty": "Medium", "topic": "Ratio", "question": "A dataset has 240 rows split between two categories in the ratio 5:3. How many rows belong to the larger category?", "expected_answer": "150 rows. The larger category has 5/8 × 240 = 150."},

    # APTITUDE - HARD (5)
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Probability", "question": "Two fair dice are rolled. What is the probability that the sum is greater than 10?", "expected_answer": "1/12. The favorable outcomes are (5,6), (6,5), and (6,6), out of 36."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Percentage", "question": "A product price is increased by 10% and then reduced by 10%. What is the overall percentage change?", "expected_answer": "A 1% decrease. Starting from 100, the value becomes 110 and then 99."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Average", "question": "The average of 10 numbers is 25. If one number, 34, is replaced by 44, what is the new average?", "expected_answer": "26. The total increases by 10, so the average increases by 1."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Work and Time", "question": "Analyst A completes a report in 4 hours and analyst B in 6 hours. How long will they take together at constant rates?", "expected_answer": "2.4 hours or 2 hours 24 minutes. Their combined rate is 1/4 + 1/6 = 5/12 report per hour."},
    {"category": "Aptitude", "difficulty": "Hard", "topic": "Data Interpretation", "question": "A company has 800 customers. 35% use service A, and 25% of the remaining customers use service B. How many customers use neither service A nor service B?", "expected_answer": "390 customers. After service A, 520 remain; 25% of 520 is 130, so 520 - 130 = 390."}
]
