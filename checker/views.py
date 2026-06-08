from django.shortcuts import render
import re

def home(request):
    result = None
    suggestions = []

    if request.method == "POST":
        password = request.POST.get("password")

        score = 0

        if len(password) >= 8:
            score += 1
        else:
            suggestions.append("Use at least 8 characters")

        if re.search(r"[A-Z]", password):
            score += 1
        else:
            suggestions.append("Add an uppercase letter")

        if re.search(r"[a-z]", password):
            score += 1
        else:
            suggestions.append("Add a lowercase letter")

        if re.search(r"\d", password):
            score += 1
        else:
            suggestions.append("Add a number")

        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            score += 1
        else:
            suggestions.append("Add a special character")

        if score <= 2:
            result = "Weak"
        elif score <= 4:
            result = "Medium"
        else:
            result = "Strong"

    return render(request, 'checker/home.html', {
    'result': result,
    'suggestions': suggestions,
    'score': score if request.method == "POST" else None
})