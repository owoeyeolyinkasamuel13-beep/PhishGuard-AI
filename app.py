from flask import Flask, render_template, request, jsonify

from predict import predict_email

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    email = request.form.get("email")

    if not email:
        return jsonify({
            "success": False,
            "message": "Please enter an email."
        })

    result = predict_email(email)

    return jsonify({
        "success": True,
        "prediction": result["prediction"],
        "confidence": result["confidence"],
        "risk_score": result["risk_score"],
        "risk_level": result["risk_level"],
        "reasons": result["reasons"],
        "url_count": result["url_count"],
        "suspicious_keyword_count": result["suspicious_keyword_count"],
        "email_address_count": result["email_address_count"],
        "ip_address_count": result["ip_address_count"],
        "html_tag_count": result["html_tag_count"]
    })


if __name__ == "__main__":
    app.run(debug=True)