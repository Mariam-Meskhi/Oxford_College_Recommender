import sqlite3

# -----------------------------
# Load data from database
# -----------------------------
def load_data():
    con = sqlite3.connect("colleges.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM colleges")
    colleges = cur.fetchall()
    headers = [col[0] for col in cur.description]
    con.close()
    return headers, colleges


# -----------------------------
# Ask user for feature importance
# -----------------------------
def ask_users(headers):
    weights = {}
    print("Please answer the following questions:\n")

    for header in headers[2:]:
        print("----------------------------------------\n")
        while True:
            user_input = input(
                f"How important is '{header}' to you?\n"
                "Rank from 1 to 5 (1 = Least Important, 5 = Most Important):\n\n> "
            )
            try:
                value = int(user_input)
                if 1 <= value <= 5:
                    weights[header] = value
                    print()
                    break
                else:
                    print("\nPlease enter a number from 1 to 5.\n")
            except ValueError:
                print("\nPlease enter a valid number.\n")
    return weights


# -----------------------------
# Calculate weighted scores
# -----------------------------
def calculate_scores(headers, colleges, weights):
    scores = []
    for college in colleges:
        college_name = college[1]
        total_score = 0
        for i in range(2, len(headers)):
            feature_name = headers[i]
            total_score += college[i] * weights[feature_name]
        scores.append((college_name, total_score))
    return scores


# -----------------------------
# Get Top 3 colleges
# -----------------------------
def get_top_3(scores):
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)
    return sorted_scores[:3]


# -----------------------------
# MAIN PROGRAM
# -----------------------------
if __name__ == "__main__":

    welcoming_text = input(
        "\nHello! Welcome to the Oxford College Recommender.\n"
        "You need to rank the features based on your priorities.\n"
        "After you finish, it will show you Top 3 colleges based on your preferences.\n"
        "Type ok to proceed:\n\n> "
    )

    if welcoming_text.lower() != "ok":
        print("\nProgram ended.\n")
        exit()

    print("\nGreat! Let's begin.\n")

    headers, colleges = load_data()
    weights = ask_users(headers)

    print("\nCalculating your results...\n")

    scores = calculate_scores(headers, colleges, weights)
    top_3 = get_top_3(scores)

    print("🏆 YOUR TOP 3 RECOMMENDED COLLEGES\n")

    for rank, (college, score) in enumerate(top_3, start=1):
        print(f"{rank}. {college}")
        print(f"   Score: {round(score, 2)}\n")

    print("Thank you for using the Oxford College Recommender!\n")
