from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def crack_safe(actual_combination):
    attempts = 0
    guess = ["0"] * len(actual_combination)

    def check_guess(guess_string):
        nonlocal attempts
        attempts += 1

        matches = 0
        for i in range(len(actual_combination)):
            if guess_string[i] == actual_combination[i]:
                matches += 1

        return matches

    current_matches = check_guess("".join(guess))

    for position in range(len(actual_combination)):
        for digit in "123456789":
            new_guess = guess.copy()
            new_guess[position] = digit

            new_matches = check_guess("".join(new_guess))

            if new_matches > current_matches:
                guess[position] = digit
                current_matches = new_matches
                break

            if new_matches < current_matches:
                break

    return {
        "attempts": attempts,
        "cracked_combination": "".join(guess)
    }

@app.route("/")
def home():
    return "safe check api is running"


@app.route("/api/crack_safe/", methods=["POST"])
def crack_safe_route():
    data = request.get_json()

    if data is None:
        return jsonify({"error": "Missing json body"}), 400

    actual_combination = data.get("actual_combination")

    if not actual_combination:
        return jsonify({"error": "actual_combination nedded"}), 400

    if len(actual_combination) != 10 or not actual_combination.isdigit():
        return jsonify({"error": "actual_combination should be a 10 digit number"}), 400

    result = crack_safe(actual_combination)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)