def check_strength(pwd):

    if not pwd:
        return "⚠️ Please enter a password."
    score = 0
    if len(pwd) >= 8: score += 1
    if any(c.isupper() for c in pwd): score += 1
    if any(c.isdigit() for c in pwd): score += 1
    if any(not c.isalnum() for c in pwd): score += 1

    if score < 2:
        return "🔴 WEAK PASSWORD\nRecommendation: Use at least 8 characters, numbers, and symbols."
    elif score == 2 or score == 3:
        return "🟡 MEDIUM STRENGTH\nRecommendation: Mix numbers, special characters, and uppercase letters."
    else:
        return "🟢 STRONG PASSWORD"