def calculate_final_result(ai_result):
    """
    Combine AI prediction and URL feature analysis.
    """

    prediction = ai_result["prediction"]
    confidence = ai_result["confidence"]
    features = ai_result["features"]

    risk_points = 0
    reasons = []

    # -----------------------------
    # HTTPS
    # -----------------------------
    if features["https"] == 0:
        risk_points += 20
        reasons.append("Website does not use HTTPS.")

    # -----------------------------
    # IP Address
    # -----------------------------
    if features["has_ip"] == 1:
        risk_points += 25
        reasons.append("URL contains an IP address.")

    # -----------------------------
    # URL Length
    # -----------------------------
    if features["url_length"] > 75:
        risk_points += 10
        reasons.append("URL is very long.")

    # -----------------------------
    # Special Characters
    # -----------------------------
    if features["special_count"] > 8:
        risk_points += 10
        reasons.append("Too many special characters.")

    # -----------------------------
    # Suspicious Keywords
    # -----------------------------
    if features["keyword_count"] > 0:
        risk_points += 10
        reasons.append("Suspicious keywords found.")

    # -----------------------------
    # Shortened URL
    # -----------------------------
    if features["shortened_url"] == 1:
        risk_points += 20
        reasons.append("Shortened URL detected.")

    # -----------------------------
    # Final Decision
    # -----------------------------
    # Final Decision (Use AI Prediction)
    final_prediction = prediction
    # -----------------------------
    # Security Score
    # -----------------------------
    security_score = max(0, 100 - risk_points)

    # -----------------------------
    # Recommendations
    # -----------------------------
    recommendations = []

    if final_prediction == "Safe":
        recommendations.append("Website appears safe based on current analysis.")
        recommendations.append("Always verify the website before entering sensitive information.")

    elif final_prediction == "Suspicious":
        recommendations.append("Do not enter passwords or OTPs.")
        recommendations.append("Verify the website owner before continuing.")
        recommendations.append("Avoid downloading files.")

    else:
        recommendations.append("Do NOT enter personal information.")
        recommendations.append("Avoid making online payments.")
        recommendations.append("Close the website immediately.")
        recommendations.append("Report the website if possible.")

    return {
        "ai_prediction": prediction,
        "confidence": confidence,
        "final_prediction": final_prediction,
        "security_score": security_score,
        "risk_points": risk_points,
        "reasons": reasons,
        "recommendations": recommendations,
        "features": features
    }