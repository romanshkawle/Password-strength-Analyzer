import string
import random
import re

def check_password_strength(password):
    # Initial score and remarks
    score = 0
    remarks = ""
    feedback = []

    # 1. Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password ki length kam se kam 8 characters honi chahiye.")

    # 2. Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek Uppercase letter (A-Z) add karein.")

    # 3. Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek Lowercase letter (a-z) add karein.")

    # 4. Digit Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Kam se kam ek number (0-9) add karein.")

    # 5. Special Character Check
    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        feedback.append("Kam se kam ek special character (@, $, !, %, *, ?, &) add karein.")

    # Strength evaluation based on score
    if score <= 2:
        remarks = "Weak (Bahut Kamzor)"
    elif score <= 4:
        remarks = "Medium (Theek-thaak)"
    else:
        remarks = "Strong (Bahut Mazboot)"

    return score, remarks, feedback


def suggest_strong_password(length=12):
    # Characters pool for strong password
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    special = "@$!%*?&"
    
    all_chars = lower + upper + digits + special

    # Ensuring at least one of each type is present
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(special)
    ]

    # Fill the rest of the password length
    password += random.choices(all_chars, k=length - 4)
    
    # Shuffle to make it unpredictable
    random.shuffle(password)
    
    return "".join(password)


# --- Main Program Execution ---
if __name__ == "__main__":
    print("=== Password Strength Analyzer ===")
    user_password = input("Apna password enter karein: ").strip()

    if not user_password:
        print("Password khali nahi ho sakta!")
    else:
        score, remarks, feedback = check_password_strength(user_password)
        
        print("\n--- Result ---")
        print(f"Strength Score: {score}/5")
        print(f"Status: {remarks}")
        
        if feedback:
            print("\nSudhar ke liye suggestions:")
            for item in feedback:
                print(f"- {item}")
        
        # Suggest an alternative if the password isn't strong
        if score < 5:
            print("\n--- Suggestion ---")
            suggestion = suggest_strong_password()
            print(f"Aap is strong password ka use kar sakte hain: {suggestion}")