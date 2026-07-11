from flask import Flask, render_template, request
from services.website_info import get_website_info

from services.url_analyzer import (
    is_valid_url,
    get_url_length,
    url_length_status,
    check_https,
    has_ip_address,
    count_special_characters,
    special_character_status
)

from services.predictor import predict_url
from services.decision_engine import calculate_final_result


# Create Flask application
app = Flask(__name__)


# ------------------------
# Home Page
# ------------------------
@app.route("/")
def home():
    return render_template("home.html")


# ------------------------
# Scanner Page
# ------------------------
@app.route("/scanner")
def scanner():
    return render_template("scanner.html")




# ------------------------
# Result Page
# ------------------------
@app.route("/result", methods=["POST"])
def result():

    url = request.form["url"]

    # ------------------------
    # Basic URL Checks
    # ------------------------

    valid = is_valid_url(url)

    length = get_url_length(url)

    length_status = url_length_status(length)

    https_status = check_https(url)

    ip_address = has_ip_address(url)

    special_count = count_special_characters(url)

    special_status = special_character_status(special_count)

    # ------------------------
    # AI Prediction
    # ------------------------

    ai_result = predict_url(url)

    website_info = get_website_info(url)

    # ------------------------
    # Final Decision
    # ------------------------

    final_result = calculate_final_result(ai_result)

    return render_template(

        "result.html",

        url=url,

        valid=valid,

        length=length,

        length_status=length_status,

        https_status=https_status,

        ip_address=ip_address,

        special_count=special_count,

        special_status=special_status,

        ai_prediction=final_result["ai_prediction"],

        prediction=final_result["final_prediction"],

        confidence=final_result["confidence"],

        security_score=final_result["security_score"],

        reasons=final_result["reasons"],

        recommendations=final_result["recommendations"],

        website_info=website_info

        

    )


# ------------------------
# Run Application
# ------------------------
if __name__ == "__main__":
    app.run(debug=True)